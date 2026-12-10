from dataclasses import dataclass
from pathlib import Path

import pymupdf

from src.config import DATA_DIR


@dataclass
class LoadedDocument:
    """One PDF of the corpus, opened and ready to be read page by page in step 2."""

    source: str  # file name, e.g. "meta_03_bid_strategies.pdf": shown as the answer's source
    title: str  # title stored inside the PDF (the file name if the PDF has none)
    page_count: int
    pdf: pymupdf.Document  # the opened PDF file


def load_documents(data_dir: Path = DATA_DIR) -> list[LoadedDocument]:
    """Open every PDF file in data_dir, sorted by file name."""
    if not data_dir.is_dir():
        raise FileNotFoundError(f"Corpus folder not found: {data_dir}")

    paths = sorted(data_dir.glob("*.pdf"))
    if not paths:
        raise FileNotFoundError(f"No PDF files found in {data_dir}")

    documents = []
    for path in paths:
        # A damaged or password-protected file is skipped with a warning,
        # so one bad file does not stop the whole pipeline.
        try:
            pdf = pymupdf.open(path)
        except pymupdf.FileDataError as error:
            print(f"WARNING: skipped {path.name} (cannot be opened: {error})")
            continue
        if pdf.needs_pass:
            print(f"WARNING: skipped {path.name} (password-protected)")
            pdf.close()
            continue

        documents.append(
            LoadedDocument(
                source=path.name,
                title=pdf.metadata.get("title") or path.stem,
                page_count=pdf.page_count,
                pdf=pdf,
            )
        )

    if not documents:
        raise RuntimeError(f"None of the PDF files in {data_dir} could be opened")
    return documents


if __name__ == "__main__":
    # Run with:  python -m src.loader
    docs = load_documents()
    for doc in docs:
        print(f"{doc.source:<44} {doc.page_count:>3} pages   {doc.title}")
    total_pages = sum(doc.page_count for doc in docs)
    print(f"\n{len(docs)} documents, {total_pages} pages in total")
