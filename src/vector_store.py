import chromadb
from chromadb.api.models.Collection import Collection
from chromadb.config import Settings

from src.chunker import Chunk
from src.config import CHROMA_DIR, COLLECTION_NAME, EMBEDDING_MODEL


def get_client() -> chromadb.ClientAPI:
    """Open the Chroma database stored in CHROMA_DIR (created if missing)."""
    return chromadb.PersistentClient(
        path=CHROMA_DIR,
        settings=Settings(anonymized_telemetry=False),  # do not send usage statistics to Chroma
    )


def build_index(chunks: list[Chunk], vectors: list[list[float]]) -> Collection:
    """Store every chunk with its vector, text and metadata in a new, empty collection."""
    client = get_client()

    # Start from scratch, so running ingest.py twice never stores the chunks twice
    if COLLECTION_NAME in [c.name for c in client.list_collections()]:
        client.delete_collection(COLLECTION_NAME)

    collection = client.create_collection(
        name=COLLECTION_NAME,
        configuration={"hnsw": {"space": "cosine"}},  # compare vectors by cosine similarity
        metadata={"embedding_model": EMBEDDING_MODEL},  # remember which model made the vectors
        embedding_function=None,  # we compute the vectors ourselves (step 4)
    )
    collection.add(
        ids=[c.id for c in chunks],
        embeddings=vectors,
        documents=[c.text for c in chunks],
        metadatas=[
            {
                "source": c.source,
                "page": c.page,
                "article_title": c.article_title,
                "article_url": c.article_url,
            }
            for c in chunks
        ],
    )
    return collection


def get_collection() -> Collection:
    """Open the stored collection, built earlier by ingest.py."""
    client = get_client()
    if COLLECTION_NAME not in [c.name for c in client.list_collections()]:
        raise RuntimeError("The index does not exist yet. Build it first with:  python ingest.py")

    collection = client.get_collection(COLLECTION_NAME, embedding_function=None)

    # Questions must be embedded with the same model as the chunks, or the search is meaningless
    built_with = (collection.metadata or {}).get("embedding_model")
    if built_with != EMBEDDING_MODEL:
        raise RuntimeError(
            f"The index was built with {built_with}, but config.py now uses {EMBEDDING_MODEL}. "
            "Rebuild it with:  python ingest.py"
        )
    return collection


if __name__ == "__main__":
    # Run with:  python -m src.vector_store   (after python ingest.py)
    collection = get_collection()
    print(f"Collection '{collection.name}' in {CHROMA_DIR}")
    print(f"  {collection.count()} chunks stored, vectors made by {collection.metadata['embedding_model']}")

    record = collection.get(limit=1, include=["documents", "metadatas", "embeddings"])
    print("\n--- One stored record ---")
    print("id:       ", record["ids"][0])
    print("metadata: ", record["metadatas"][0])
    print("vector:   ", [round(float(x), 3) for x in record["embeddings"][0][:6]], "...")
    print("text:     ", record["documents"][0][:200].replace("\n", " "), "...")
