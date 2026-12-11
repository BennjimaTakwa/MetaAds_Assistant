"""Run the 5 test cases of the evaluation (T1-T5) and save the results in evaluation_results.md.

Build the index first (python ingest.py), then:
    python evaluate.py
"""

from datetime import date
from pathlib import Path

from src.config import LLM_MODEL, MIN_SIMILARITY, TOP_K
from src.generator import answer_question

TESTS = [
    ("T1: explicit", "What is a bid cap?"),
    ("T2: explicit", "How much can Meta overspend my daily budget?"),
    ("T3: multi-passage", "How much time from posting an ad to having the first purchase?"),
    ("T4: reformulation", "Can Facebook spend more money than what I set per day?"),
    ("T5: not in the corpus", "How much does a Google Ads click cost?"),
]

RESULTS_FILE = Path(__file__).resolve().parent / "evaluation_results.md"


def main() -> None:
    lines = [
        f"# Evaluation results ({date.today()})",
        "",
        f"LLM: {LLM_MODEL} | Top-k: {TOP_K} | minimum similarity: {MIN_SIMILARITY}",
        "",
    ]
    for name, question in TESTS:
        answer = answer_question(question)
        cited = [f"[{n}] {c.source}, page {c.page} ({c.article_title})" for n, c in answer.sources]

        print(f"\n==================== {name} ====================")
        print(f"Q: {question}\n")
        print(answer.text)
        print("\nCited sources:", "; ".join(cited) or "none")
        if answer.unverified_numbers:
            print("Figures not found in the sources:", answer.unverified_numbers)

        lines += [f"## {name}", "", f"**Question:** {question}", "", "**Generated answer:**", "", answer.text, ""]
        if answer.unverified_numbers:
            lines += [f"**Figures not found in the sources:** {', '.join(answer.unverified_numbers)}", ""]
        lines += ["**Cited sources:**", ""] + [f"- {c}" for c in cited or ["none"]] + [""]
        lines += [
            "**Top-k chunks retrieved:**",
            "",
            "| # | similarity | sent to the LLM | chunk id | source | page | article |",
            "|---|---|---|---|---|---|---|",
        ]
        for rank, c in enumerate(answer.retrieved, start=1):
            used = "yes" if c.similarity >= MIN_SIMILARITY else "no"
            lines.append(
                f"| {rank} | {c.similarity:.2f} | {used} | `{c.id}` | {c.source} | {c.page} | {c.article_title} |"
            )
        lines.append("")

    RESULTS_FILE.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nResults saved in {RESULTS_FILE.name}")


if __name__ == "__main__":
    main()
