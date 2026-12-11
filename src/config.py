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
# Number of closest chunks taken for each question. 8 (about 1,300 tokens) lets the LLM
# combine several articles, e.g. ad review time + learning phase for "when will I get sales?"
TOP_K = 8
# Chunks scoring below this are ignored; if none is left, the app answers "not enough information".
# Tested on 20 questions: clearly worded questions the documents answer scored 0.72-0.85,
# unrelated questions 0.39-0.61, related marketing topics not covered (Google Ads, SEO) 0.65-0.68.
# Questions in everyday words score lower ("time from posting to first purchase": useful chunks
# at 0.62-0.66), so the threshold is 0.60: it still blocks clearly unrelated questions,
# and the LLM (step 7 rules) refuses the related-but-not-covered ones.
MIN_SIMILARITY = 0.60

# Step 8: LLM used through the Groq API (free key in .env, see .env.example)
LLM_MODEL = "openai/gpt-oss-120b"
LLM_TEMPERATURE = 0.2  # low = factual answers that stay close to the sources
LLM_MAX_TOKENS = 3000  # upper limit for the model's reasoning + the answer
# How long gpt-oss thinks before answering: "medium" follows the rules more carefully than "low"
# (fewer figures added from general knowledge), for a few more seconds per answer
LLM_REASONING_EFFORT = "medium"
