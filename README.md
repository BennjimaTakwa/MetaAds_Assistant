# RAG Question-Answering App

A question-answering application based on Retrieval-Augmented Generation (RAG).
It answers questions using a document corpus and shows the sources (document and page) behind each answer.

> Work in progress: sections marked TODO will be completed as the project advances.

## Corpus

**Theme: Meta advertising (Facebook & Instagram ads), from a media buyer's point of view.**

The corpus is a subset of the public [Meta Business Help Center](https://www.facebook.com/business/help):
26 official articles (English), grouped by topic into 5 PDF documents (34 pages in total), stored in [`data/`](data/).

How the PDFs were made: each article page was downloaded on 2026-12-10, its article text was kept without changes,
and the site's menus, login boxes and footers were removed. Each article starts with its title and its source link,
and every page has a footer with the topic and the page number. Meta updates these pages over time,
so the live versions may differ.

| File | Topic | Articles (official sources) | Pages |
|---|---|---|---|
| `meta_01_auction_delivery.pdf` | Ad auction and ad delivery | [About Ad Auctions](https://www.facebook.com/business/help/430291176997542)<br>[About ad relevance diagnostics](https://www.facebook.com/business/help/403110480493160)<br>[How to Use Ad Relevance Diagnostics](https://www.facebook.com/business/help/436113280262012)<br>[Troubleshoot Ad Performance: You're Not Receiving Enough Results](https://www.facebook.com/business/help/284656872650053) | 5 |
| `meta_02_learning_performance_goals.pdf` | Learning phase and performance goals | [About the learning phase for ad sets in Meta Ads Manager](https://www.facebook.com/business/help/112167992830700)<br>[About Learning Limited](https://www.facebook.com/business/help/269269737396981)<br>[About Performance Goals](https://www.facebook.com/business/help/355670007911605)<br>[About ROAS goal](https://www.facebook.com/business/help/1113453135474912) | 7 |
| `meta_03_bid_strategies.pdf` | Bid strategies and cost controls | [About Meta Bid Strategies](https://www.facebook.com/business/help/1619591734742116)<br>[About Bid Cap](https://www.facebook.com/business/help/272503946776144)<br>[Best Practices for Bid Cap](https://www.facebook.com/business/help/586282251886816)<br>[About cost per result goal](https://www.facebook.com/business/help/272336376749096) | 5 |
| `meta_04_budgets_scheduling.pdf` | Budgets and ad scheduling | [About budgets in Meta Ads Manager](https://www.facebook.com/business/help/214319341922580)<br>[About Advantage+ campaign budget](https://www.facebook.com/business/help/153514848493595)<br>[About Daily Budgets](https://www.facebook.com/business/help/190490051321426)<br>[About Lifetime Budgets](https://www.facebook.com/business/help/1844835042445690)<br>[About Changing Your Daily Budget](https://www.facebook.com/business/help/525189242169568)<br>[Best Practices for Minimum Budgets](https://www.facebook.com/business/help/203183363050448)<br>[About Scheduling Ads](https://www.facebook.com/business/help/1037425549606837)<br>[Schedule An Ad Set in Meta Ads Manager](https://www.facebook.com/business/help/1381935425400769) | 9 |
| `meta_05_objectives_audience_creative.pdf` | Objectives, audience, placements, A/B testing and creative | [How to choose an ad objective in Meta Ads Manager](https://www.facebook.com/business/help/1438417719786914)<br>[About Advantage+ audience](https://www.facebook.com/business/help/273363992030035)<br>[About Advantage+ placements](https://www.facebook.com/business/help/196554084569964)<br>[Best practices for placements](https://www.facebook.com/business/help/23942209872116948)<br>[About A/B testing for Meta Ads](https://www.facebook.com/business/help/1738164643098669)<br>[Creative best practices for text in ads](https://www.facebook.com/business/help/223409425500940) | 8 |

## Installation

Requires Python 3.13.

```bash
git clone <repo-url>
cd rag-project
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

Create your `.env` file from the template and add your Groq API key:

```bash
copy .env.example .env        # Windows
# cp .env.example .env        # macOS / Linux
```

## Usage

**1. Build the index** (steps 1–5, about 10 seconds; the first run also downloads the embedding model, ~130 MB):

```bash
python ingest.py
```

This reads the PDFs in `data/`, cleans and chunks the text, computes the embeddings and stores them in `chroma_db/`.
Run it again whenever the PDFs or the settings in `src/config.py` change.

**2. Launch the app** (steps 6–8 run for each question; needs the Groq API key in `.env`):

```bash
streamlit run app.py
```

The app opens in the browser at http://localhost:8501. It offers:

- a chat box: each answer cites its sources as [1], [2]… and lists them (PDF file, page, Meta article link);
- **Diagnostic mode** (sidebar switch): shows the Top-k (8) retrieved chunks, their similarity scores, and which ones were sent to the LLM;
- an "insufficient information" warning when the documents do not cover the question;
- the conversation history for the session (sidebar button to clear it) and example questions to try.

Each step can also be run on its own to see its output, for example `python -m src.retriever`.

**3. Run the evaluation** (5 test questions; results saved in `evaluation_results.md`):

```bash
python evaluate.py
```

## Project structure

```
rag-project/
├── data/                  # corpus: 5 PDFs (Meta Business Help Center articles)
├── src/
│   ├── config.py          # all settings (paths, chunk size, models, top-k, threshold)
│   ├── loader.py          # step 1: load the PDFs
│   ├── parser.py          # step 2: extract and clean the text, split by article and page
│   ├── chunker.py         # step 3: chunks + metadata (source, page, article, link)
│   ├── embedder.py        # step 4: embeddings (BAAI/bge-small-en-v1.5, local)
│   ├── vector_store.py    # step 5: Chroma index on disk
│   ├── retriever.py       # step 6: top-k chunks + minimum similarity
│   ├── prompt.py          # step 7: prompt (media buyer role, rules, numbered sources)
│   └── generator.py       # step 8: answer with Groq + cited sources
├── ingest.py              # indexing: steps 1-5 (run once)
├── app.py                 # Streamlit interface: steps 6-8 (each question)
├── evaluate.py            # runs the 5 test questions -> evaluation_results.md
├── .streamlit/config.toml # Streamlit settings (no usage statistics)
├── requirements.txt
└── .env.example           # API key template (copy to .env)
```
