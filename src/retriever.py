from dataclasses import dataclass

from src.config import MIN_SIMILARITY, TOP_K
from src.embedder import embed_query
from src.vector_store import get_collection


@dataclass
class RetrievedChunk:
    """A chunk found for a question, with its similarity score."""

    id: str
    text: str
    source: str
    page: int
    article_title: str
    article_url: str
    similarity: float  # 1 = same meaning, 0 = unrelated


def retrieve(question: str, top_k: int = TOP_K) -> list[RetrievedChunk]:
    """Find the top_k chunks closest in meaning to the question, best first."""
    result = get_collection().query(
        query_embeddings=[embed_query(question)],
        n_results=top_k,
        include=["documents", "metadatas", "distances"],
    )
    chunks = []
    for chunk_id, text, metadata, distance in zip(
        result["ids"][0], result["documents"][0], result["metadatas"][0], result["distances"][0]
    ):
        chunks.append(
            RetrievedChunk(
                id=chunk_id,
                text=text,
                similarity=1 - distance,  # Chroma gives the cosine distance = 1 - similarity
                **metadata,  # source, page, article_title, article_url
            )
        )
    return chunks


def keep_relevant(chunks: list[RetrievedChunk], min_similarity: float = MIN_SIMILARITY) -> list[RetrievedChunk]:
    """Drop the chunks that are too far from the question. An empty list means: not enough information."""
    return [c for c in chunks if c.similarity >= min_similarity]


if __name__ == "__main__":
    # Run with:  python -m src.retriever   (after python ingest.py)
    for question in [
        "When should I run my ads?",
        "What is a bid cap?",
        "How do I bake a chocolate cake?",
    ]:
        chunks = retrieve(question)
        relevant = keep_relevant(chunks)
        print(f'\nQ: "{question}"')
        for c in chunks:
            mark = "kept   " if c in relevant else "ignored"
            print(f"   {c.similarity:.2f}  {mark}  {c.source}, page {c.page}  [{c.article_title}]")
        if not relevant:
            print("   -> Not enough information in the documents.")
