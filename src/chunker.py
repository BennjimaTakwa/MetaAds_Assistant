from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.config import CHUNK_OVERLAP, CHUNK_SIZE
from src.loader import load_documents
from src.parser import Section, parse_documents


@dataclass
class Chunk:
    """A short passage of the corpus with its metadata: the unit that is searched."""

    id: str  # unique name, e.g. "meta_04_budgets_scheduling_p8_c2"
    text: str  # article title + passage: what gets embedded and given to the LLM
    source: str  # PDF file name
    page: int
    article_title: str
    article_url: str


def make_splitter() -> RecursiveCharacterTextSplitter:
    """Cut at paragraph breaks first, then line breaks, then sentence ends, then spaces."""
    return RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
        keep_separator="end",  # keep the "." at the end of its sentence
    )


def chunk_sections(sections: list[Section]) -> list[Chunk]:
    """Split every section into chunks. A chunk never mixes two pages or two articles."""
    splitter = make_splitter()
    chunks = []
    chunks_per_page = Counter()  # numbers the chunks of each page: c1, c2, ...
    for section in sections:
        for passage in splitter.split_text(section.text):
            key = (section.source, section.page)
            chunks_per_page[key] += 1
            chunks.append(
                Chunk(
                    id=f"{Path(section.source).stem}_p{section.page}_c{chunks_per_page[key]}",
                    # The article title gives context to short passages such as
                    # "- Set a schedule while creating your ad set"
                    text=f"{section.article_title}\n\n{passage}",
                    source=section.source,
                    page=section.page,
                    article_title=section.article_title,
                    article_url=section.article_url,
                )
            )
    return chunks


if __name__ == "__main__":
    # Run with:  python -m src.chunker
    sections = parse_documents(load_documents())
    chunks = chunk_sections(sections)

    lengths = [len(c.text) for c in chunks]
    print(f"{len(sections)} sections -> {len(chunks)} chunks")
    print(
        f"Chunk length in characters: min {min(lengths)}, "
        f"average {sum(lengths) // len(lengths)}, max {max(lengths)}"
    )
    for source, count in sorted(Counter(c.source for c in chunks).items()):
        print(f"  {source:<44} {count:>3} chunks")
    print("Duplicate ids (should be 0):", len(chunks) - len({c.id for c in chunks}))

    # Show two consecutive chunks of the same article, to see the overlap
    for first, second in zip(chunks, chunks[1:]):
        if first.article_title == second.article_title and first.page == second.page:
            break
    for chunk in (first, second):
        print(f"\n--- Chunk {chunk.id} ---")
        print(f"metadata: source={chunk.source} | page={chunk.page} | article={chunk.article_title}")
        print(f"          url={chunk.article_url}")
        print(f"text ({len(chunk.text)} characters):")
        print(chunk.text)
