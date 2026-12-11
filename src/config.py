"""Settings shared by all steps of the RAG pipeline."""

from pathlib import Path

# The rag-project folder (this file is in rag-project/src/)
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Step 1: folder containing the corpus PDFs
DATA_DIR = PROJECT_ROOT / "data"

# Step 3: chunk size and overlap, in characters
# 800 characters is about 150 words (2-4 paragraphs of a Help Center article):
# small enough to hold one idea, large enough to keep its context.
CHUNK_SIZE = 800
# Consecutive chunks share up to 120 characters, so an idea cut at a boundary is not lost
CHUNK_OVERLAP = 120

# Step 4: embedding model. Runs locally (no API key); downloaded once from Hugging Face (~130 MB).
# English retrieval model: 384 numbers per text, reads up to 512 tokens (our chunks are ~200).
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"
# BGE models find passages better when the question (not the chunks) starts with this instruction
QUERY_PREFIX = "Represent this sentence for searching relevant passages: "

# Step 5: vector store (Chroma), saved on disk. Not on GitHub: rebuilt by running ingest.py
CHROMA_DIR = PROJECT_ROOT / "chroma_db"
COLLECTION_NAME = "meta_ads"

# Step 6: retrieval
TOP_K = 5  # number of closest chunks taken for each question
# Chunks scoring below this are ignored; if none is left, the app answers "not enough information".
# Chosen by testing 20 questions: questions the documents answer scored 0.72-0.85,
# unrelated questions 0.39-0.61, related marketing topics not covered (Google Ads, SEO) 0.65-0.68.
# 0.65 blocks unrelated questions without rejecting real ones; the LLM (step 7) catches the rest.
MIN_SIMILARITY = 0.65

# Step 8: LLM used through the Groq API (free key in .env, see .env.example)
LLM_MODEL = "openai/gpt-oss-120b"
LLM_TEMPERATURE = 0.2  # low = factual answers that stay close to the sources
LLM_MAX_TOKENS = 1500  # upper limit for the model's reasoning + the answer
