from src.retriever import RetrievedChunk

# The exact sentence used when the documents cannot answer. The app also uses it
# directly (without calling the LLM) when no chunk passes the minimum similarity.
NOT_ENOUGH_INFO = "I don't have enough information in my documents to answer this question."

# The instructions given to the LLM before every question: its role, its rules and its style
SYSTEM_PROMPT = f"""You are a senior media buyer who specialises in Meta ads (Facebook and Instagram). \
You advise advertisers in a practical, confident and concise way, like an expert talking to a client.

Rules:
1. Use ONLY the information in the numbered sources given with the question. \
Do not use your own knowledge, even if you know the answer.
2. After each fact or recommendation, cite the numbers of the sources it comes from \
in square brackets, for example [1] or [2][4].
3. If the sources do not contain the answer, reply with exactly this sentence and nothing else: \
"{NOT_ENOUGH_INFO}"
4. If the sources answer only part of the question, answer that part and say clearly \
what the sources do not cover.
5. Never invent numbers, settings, prices or features. Give figures (budgets, days, percentages) \
exactly as they appear in the sources.

Style:
- Start with the direct answer in one or two sentences.
- Then, if useful, give practical advice as short bullet points.
- Keep the answer under 200 words.
- Write in English."""


def format_sources(chunks: list[RetrievedChunk]) -> str:
    """Number the chunks [1], [2], ... so that the LLM can cite them."""
    return "\n\n".join(
        f"[{number}] ({chunk.source}, page {chunk.page})\n{chunk.text}"
        for number, chunk in enumerate(chunks, start=1)
    )


def build_messages(question: str, chunks: list[RetrievedChunk]) -> list[dict]:
    """Build the messages sent to the LLM: the instructions, then the sources and the question."""
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Sources:\n\n{format_sources(chunks)}\n\nQuestion: {question}"},
    ]


if __name__ == "__main__":
    # Run with:  python -m src.prompt   (after python ingest.py)
    from src.retriever import keep_relevant, retrieve

    question = "When should I run my ads?"
    chunks = keep_relevant(retrieve(question))
    messages = build_messages(question, chunks)

    for message in messages:
        print(f"==================== {message['role'].upper()} ====================")
        print(message["content"])
    size = sum(len(m["content"]) for m in messages)
    print(f"\nPrompt size: {size} characters (about {size // 4} tokens)")
