"""Settings shared by all steps of the RAG pipeline."""

from pathlib import Path

# The rag-project folder (this file is in rag-project/src/)
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Step 1: folder containing the corpus PDFs
DATA_DIR = PROJECT_ROOT / "data"
