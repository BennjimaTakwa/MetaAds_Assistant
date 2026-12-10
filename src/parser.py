import re
import unicodedata
from dataclasses import dataclass

from src.loader import LoadedDocument, load_documents

# Every page of the corpus PDFs ends with a footer such as
# "Meta Ads: Budgets and ad scheduling  |  Source: Meta Business Help Center  |  Page 1 of 9"
FOOTER = re.compile(r"^Meta Ads: .*\|\s*Page \d+ of \d+$")

# Each article in the corpus PDFs starts with its title, followed by a line "Source: <url>"
SOURCE_LINE = re.compile(r"^Source: (https?://\S+)$")

LIGATURES = "ﬀﬁﬂﬃﬄ"  # single characters that some PDF fonts use for "ff", "fi", "fl", "ffi", "ffl"


@dataclass
class Section:
    """The text of one article on one page: what step 3 cuts into chunks."""

    text: str
    source: str  # PDF file name
    page: int  # page number in the PDF, starting at 1
    article_title: str
    article_url: str  # "" if the PDF has no "Source:" lines


def clean_text(text: str) -> str:
    """Fix the characters of one text block and put it on a single line."""
    text = unicodedata.normalize("NFKC", text)  # "ﬃ" -> "ffi", non-breaking space -> space
    text = text.replace("•", "-")  # bullet points
    return " ".join(text.split())  # line breaks and repeated spaces -> one space


def read_blocks(doc: LoadedDocument) -> list[tuple[int, str]]:
    """Read the text blocks (paragraphs, headings, bullets) of every page, cleaned."""
    blocks = []
    for page_number, page in enumerate(doc.pdf, start=1):
        for block in page.get_text("blocks", sort=True):
            text, block_type = block[4], block[6]
            if block_type != 0:  # 1 = image
                continue
            text = clean_text(text)
            if text and not FOOTER.match(text):
                blocks.append((page_number, text))
    return blocks


def parse_document(doc: LoadedDocument) -> list[Section]:
    """Extract the clean text of one PDF, split by article and by page."""
    blocks = read_blocks(doc)

    # An article starts with its title: the block just before a "Source:" line
    starts = [i - 1 for i, (_, text) in enumerate(blocks) if i > 0 and SOURCE_LINE.match(text)]

    if not starts:
        # A PDF without "Source:" lines is treated as one single article
        articles = [(doc.title, "", blocks)]
    else:
        # The blocks before the first article (document title and intro) are left out
        articles = []
        for n, start in enumerate(starts):
            end = starts[n + 1] if n + 1 < len(starts) else len(blocks)
            title = blocks[start][1]
            url = SOURCE_LINE.match(blocks[start + 1][1]).group(1)
            articles.append((title, url, blocks[start + 2 : end]))

    sections = []
    for title, url, article_blocks in articles:
        # Group the article's blocks by page, with a blank line between paragraphs
        pages = {}
        for page_number, text in article_blocks:
            pages.setdefault(page_number, []).append(text)
        for page_number, texts in pages.items():
            sections.append(
                Section(
                    text="\n\n".join(texts),
                    source=doc.source,
                    page=page_number,
                    article_title=title,
                    article_url=url,
                )
            )
    return sections


def parse_documents(docs: list[LoadedDocument]) -> list[Section]:
    """Parse every loaded PDF."""
    sections = []
    for doc in docs:
        sections.extend(parse_document(doc))
    return sections


if __name__ == "__main__":
    # Run with:  python -m src.parser
    docs = load_documents()
    sections = parse_documents(docs)

    for doc in docs:
        doc_sections = [s for s in sections if s.source == doc.source]
        articles = {s.article_title for s in doc_sections}
        characters = sum(len(s.text) for s in doc_sections)
        print(
            f"{doc.source:<44} {len(articles):>2} articles {len(doc_sections):>3} sections"
            f" {characters:>7} characters"
        )
    print(f"\nTotal: {len(sections)} sections")

    all_text = "\n".join(s.text for s in sections)
    print("Checks (should all be 0):")
    print("  ligatures left:", sum(all_text.count(c) for c in LIGATURES))
    print("  page footers left:", len(re.findall(r"Page \d+ of \d+", all_text)))
    print("  'Source:' lines left:", len(re.findall(r"^Source: ", all_text, flags=re.M)))

    example = next((s for s in sections if "Scheduling" in s.article_title), sections[0])
    print("\n--- Example section ---")
    print(f"source: {example.source} | page {example.page}")
    print(f"article: {example.article_title} ({example.article_url})")
    print(example.text[:700])
