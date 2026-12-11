import os
import re
from dataclasses import dataclass, field
from functools import lru_cache

from dotenv import load_dotenv
from groq import Groq

from src.config import LLM_MAX_TOKENS, LLM_MODEL, LLM_REASONING_EFFORT, LLM_TEMPERATURE, PROJECT_ROOT
from src.prompt import NOT_ENOUGH_INFO, build_messages
from src.retriever import RetrievedChunk, keep_relevant, retrieve


@dataclass
class Answer:
    """The result for one question: the answer, its sources, and what retrieval found."""

    text: str
    sources: list[tuple[int, RetrievedChunk]]  # (number cited in the answer, chunk): only the cited ones
    retrieved: list[RetrievedChunk]  # the top-k chunks found in step 6 (for the diagnostic mode)
    unverified_numbers: list[str] = field(default_factory=list)  # numbers not found in the sources


@lru_cache(maxsize=1)
def get_client() -> Groq:
    """Connect to Groq with the API key stored in .env (never in the code)."""
    load_dotenv(PROJECT_ROOT / ".env")
    api_key = os.getenv("GROQ_API_KEY", "")
    if not api_key.startswith("gsk_"):
        raise RuntimeError("No Groq API key found: copy .env.example to .env and put your key in it.")
    return Groq(api_key=api_key)


def generate(question: str, chunks: list[RetrievedChunk]) -> str:
    """Send the prompt (step 7) to the LLM and return its answer."""
    response = get_client().chat.completions.create(
        model=LLM_MODEL,
        messages=build_messages(question, chunks),
        temperature=LLM_TEMPERATURE,
        max_completion_tokens=LLM_MAX_TOKENS,
        reasoning_effort=LLM_REASONING_EFFORT,
    )
    text = response.choices[0].message.content.strip()
    # gpt-oss sometimes writes citations as 【2】 or 【2†source】: turn them into [2]
    return re.sub(r"【(\d+)[^】]*】", r"[\1]", text)


def cited_sources(text: str, chunks: list[RetrievedChunk]) -> list[tuple[int, RetrievedChunk]]:
    """Find the source numbers cited in the answer, such as [1] or [2][4]."""
    cited = {int(n) for n in re.findall(r"\[(\d+)\]", text)}
    return [(n, chunk) for n, chunk in enumerate(chunks, start=1) if n in cited]


NUMBER = re.compile(r"\d+(?:[.,]\d+)?")


def unverified_numbers(text: str, question: str, chunks: list[RetrievedChunk]) -> list[str]:
    """Numbers in the answer that appear neither in the chunks given to the LLM nor in the question.

    The prompt forbids adding figures, but an LLM can still slip one in from its general
    knowledge: this check catches it so that the app can warn the user.
    """
    allowed = set(NUMBER.findall(question + " " + " ".join(c.text for c in chunks)))
    answer = re.sub(r"\[\d+\]", " ", text)  # ignore the citation markers [1], [2]...
    found = []
    for number in NUMBER.findall(answer):
        if number not in allowed and number not in found:
            found.append(number)
    return found


def answer_question(question: str) -> Answer:
    """Steps 6 to 8: retrieve the chunks, build the prompt, generate the answer with its sources."""
    retrieved = retrieve(question)
    relevant = keep_relevant(retrieved)

    # No chunk is close enough to the question: do not call the LLM at all
    if not relevant:
        return Answer(NOT_ENOUGH_INFO, [], retrieved)

    text = generate(question, relevant)

    # The LLM found that the chunks do not contain the answer
    if text.strip('" ').startswith(NOT_ENOUGH_INFO):
        return Answer(NOT_ENOUGH_INFO, [], retrieved)

    return Answer(text, cited_sources(text, relevant), retrieved, unverified_numbers(text, question, relevant))


if __name__ == "__main__":
    # Run with:  python -m src.generator   (after python ingest.py)
    for question in [
        "When should I run my ads?",
        "How much does a Google Ads click cost?",
        "How do I bake a chocolate cake?",
    ]:
        answer = answer_question(question)
        print(f'\n==================== Q: "{question}" ====================')
        print(answer.text)
        if answer.unverified_numbers:
            print("\nWARNING - figures not found in the sources:", answer.unverified_numbers)
        if answer.sources:
            print("\nSources:")
            for number, chunk in answer.sources:
                print(f"  [{number}] {chunk.source}, page {chunk.page} - {chunk.article_title}")
                print(f"      {chunk.article_url}")
