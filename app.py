"""Streamlit interface: runs steps 6 to 8 of the RAG pipeline for each question.

Build the index first (python ingest.py), then launch:
    streamlit run app.py
"""

import groq
import streamlit as st

from src.config import EMBEDDING_MODEL, LLM_MODEL, MIN_SIMILARITY, TOP_K
from src.embedder import get_model
from src.generator import Answer, answer_question
from src.prompt import NOT_ENOUGH_INFO
from src.vector_store import get_collection

EXAMPLE_QUESTIONS = [
    "When should I run my ads?",
    "Why did a cheaper ad win the auction?",
    "How long does the learning phase last?",
    "How big should my daily budget be with a cost per result goal?",
    "How much does a Google Ads click cost?",  # not covered by the documents
]

st.set_page_config(page_title="Meta Ads Assistant", page_icon="📊")


def md(text: str) -> str:
    """Escape "$" so that Streamlit shows prices like $25 instead of reading them as math formulas."""
    return text.replace("$", "\\$")


@st.cache_resource(show_spinner="Loading the embedding model and the index...")
def load_resources() -> int:
    """Load the embedding model and open the index once, when the app starts."""
    get_model()
    return get_collection().count()


def show_sources(answer: Answer) -> None:
    st.markdown("**Sources**")
    for number, chunk in answer.sources:
        article = f"[{chunk.article_title}]({chunk.article_url})" if chunk.article_url else chunk.article_title
        st.markdown(f"[{number}] **{chunk.source}**, page {chunk.page}: {article}")


def show_diagnostics(answer: Answer) -> None:
    """Diagnostic mode: the chunks found by retrieval (step 6), with their similarity scores."""
    with st.expander(f"Diagnostic: the {len(answer.retrieved)} chunks retrieved", icon="🔍"):
        st.caption(
            f"Similarity: 1 = same meaning, 0 = unrelated. Chunks below {MIN_SIMILARITY} are ignored. "
            "Chunk #n is the source [n] cited in the answer."
        )
        for rank, chunk in enumerate(answer.retrieved, start=1):
            kept = chunk.similarity >= MIN_SIMILARITY
            status = "sent to the LLM" if kept else "ignored (too far from the question)"
            with st.container(border=True):
                st.markdown(
                    f"{'✅' if kept else '❌'} **#{rank} · similarity {chunk.similarity:.2f}** · {status}  \n"
                    f"`{chunk.id}` · {chunk.source}, page {chunk.page}"
                )
                st.markdown(md(chunk.text))


def show_answer(answer: Answer, diagnostic: bool) -> None:
    if answer.text == NOT_ENOUGH_INFO:
        st.warning(answer.text, icon="⚠️")
    else:
        st.markdown(md(answer.text))
        if answer.unverified_numbers:
            st.warning(
                f"Check these figures before using them: {', '.join(answer.unverified_numbers)}. "
                "They do not appear in the retrieved sources.",
                icon="🔎",
            )
        if answer.sources:
            show_sources(answer)
    if diagnostic:
        show_diagnostics(answer)


# The conversation history is kept for the whole session (until the page is closed or cleared)
if "history" not in st.session_state:
    st.session_state.history = []

try:
    chunk_count = load_resources()
except RuntimeError as error:  # for example: the index has not been built yet
    st.error(str(error))
    st.stop()

with st.sidebar:
    st.header("Settings")
    diagnostic = st.toggle(
        "Diagnostic mode", help="Show the chunks retrieved for each question, with their similarity scores."
    )
    if st.button("Clear the conversation", icon="🗑️", width="stretch"):
        st.session_state.history = []

    st.subheader("Try a question")
    for example in EXAMPLE_QUESTIONS:
        if st.button(example, width="stretch"):
            st.session_state.pending_question = example

    st.subheader("About")
    st.caption(
        f"Corpus: 26 official Meta Business Help Center articles in 5 PDFs ({chunk_count} chunks).  \n"
        f"Embeddings: {EMBEDDING_MODEL}  \n"
        f"Retrieval: top {TOP_K} chunks, minimum similarity {MIN_SIMILARITY}  \n"
        f"LLM: {LLM_MODEL} (Groq)"
    )

st.title("📊 Meta Ads Assistant")
st.caption(
    "Your media buyer assistant for Facebook and Instagram ads. Answers come only from official "
    "Meta Business Help Center articles, with their sources. Not affiliated with Meta."
)

# Show the previous questions and answers of this session
for turn in st.session_state.history:
    with st.chat_message("user"):
        st.markdown(md(turn["question"]))
    with st.chat_message("assistant"):
        show_answer(turn["answer"], diagnostic)

question = st.chat_input("Ask about Meta ads: budgets, bidding, scheduling, learning phase...")
question = question or st.session_state.pop("pending_question", None)

if question:
    with st.chat_message("user"):
        st.markdown(md(question))
    with st.chat_message("assistant"):
        try:
            with st.spinner("Searching the documents and writing the answer..."):
                answer = answer_question(question)
        except (groq.APIError, RuntimeError) as error:  # no internet, invalid key, rate limit...
            st.error(f"The answer could not be generated: {error}")
            st.stop()
        show_answer(answer, diagnostic)
    st.session_state.history.append({"question": question, "answer": answer})
