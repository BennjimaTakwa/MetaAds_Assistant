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
