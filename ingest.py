"""Build the index: runs steps 1 to 5 of the RAG pipeline.

Run it once, and again whenever the PDFs in data/ or the settings in src/config.py change:
    python ingest.py
"""

import time

from src.chunker import chunk_sections
from src.config import CHROMA_DIR
from src.embedder import embed_texts
from src.loader import load_documents
from src.parser import parse_documents
from src.vector_store import build_index


def main() -> None:
    start = time.perf_counter()

    print("Step 1 - Loading the PDFs...")
    docs = load_documents()
    print(f"         {len(docs)} documents, {sum(d.page_count for d in docs)} pages")

    print("Step 2 - Parsing and cleaning the text...")
    sections = parse_documents(docs)
    print(f"         {len(sections)} sections from {len({s.article_url for s in sections})} articles")

    print("Step 3 - Chunking...")
    chunks = chunk_sections(sections)
    print(f"         {len(chunks)} chunks")

    print("Step 4 - Computing the embeddings (first run downloads the model)...")
    vectors = embed_texts([c.text for c in chunks])
    print(f"         {len(vectors)} vectors of {len(vectors[0])} numbers")

    print("Step 5 - Storing in the vector store...")
    collection = build_index(chunks, vectors)
    print(f"         {collection.count()} chunks saved in {CHROMA_DIR}")

    print(f"\nIndex ready in {time.perf_counter() - start:.0f} seconds.")


if __name__ == "__main__":
    main()
