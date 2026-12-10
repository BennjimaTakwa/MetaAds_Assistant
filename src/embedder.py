from functools import lru_cache

from sentence_transformers import SentenceTransformer

from src.config import EMBEDDING_MODEL, QUERY_PREFIX


@lru_cache(maxsize=1)
def get_model() -> SentenceTransformer:
    """Load the embedding model once, then reuse it (loading takes a few seconds)."""
    return SentenceTransformer(EMBEDDING_MODEL)


def embed_texts(texts: list[str]) -> list[list[float]]:
    """Turn chunk texts into vectors (one list of 384 numbers per text)."""
    vectors = get_model().encode(
        texts,
        batch_size=32,
        normalize_embeddings=True,  # length 1: similarity = cosine of the angle between vectors
        show_progress_bar=len(texts) > 32,
    )
    return vectors.tolist()


def embed_query(question: str) -> list[float]:
    """Turn a user question into a vector, with the same model as the chunks."""
    vector = get_model().encode(question, prompt=QUERY_PREFIX, normalize_embeddings=True)
    return vector.tolist()


if __name__ == "__main__":
    # Run with:  python -m src.embedder
    from src.chunker import chunk_sections
    from src.loader import load_documents
    from src.parser import parse_documents

    chunks = chunk_sections(parse_documents(load_documents()))
    vectors = embed_texts([c.text for c in chunks])
    print(f"{len(vectors)} chunks -> {len(vectors)} vectors of {len(vectors[0])} numbers each")
    print("First numbers of the first vector:", [round(x, 3) for x in vectors[0][:6]])

    # Quick test: which chunk is closest in meaning to each question?
    # (vectors have length 1, so the dot product is the cosine similarity: 1 = same meaning)
    for question in ["When should I run my ads?", "Why did a cheaper ad win the auction?"]:
        q = embed_query(question)
        scores = [sum(a * b for a, b in zip(q, v)) for v in vectors]
        best = max(range(len(chunks)), key=scores.__getitem__)
        print(f'\nQ: "{question}"')
        print(f"   closest chunk: {chunks[best].id} (similarity {scores[best]:.2f})")
        print(f"   article: {chunks[best].article_title}")
