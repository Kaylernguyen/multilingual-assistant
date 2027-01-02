"""Recall@k for the retrieval baseline.

Run from the repo root:
    .venv\\Scripts\\python -m evals.recall
"""

import re
import time
from collections import defaultdict
from pathlib import Path

from src.retrieval.search import build_index, load_model, search

ROOT = Path(__file__).resolve().parents[1]
QUESTIONS_FILE = ROOT / "data" / "eval" / "questions.md"
K = 5


def load_questions(path: Path) -> list[dict]:
    """Parse questions.md into a list of dicts:
    {"id": "Q1", "language": "VI", "type": "single-fact", "question": "...", "sources": [url, ...]}
    """
    questions = []
    for block in re.split(r"^## ", path.read_text(encoding="utf-8"), flags=re.M)[1:]:
        lines = block.strip().splitlines()
        q = {"id": lines[0].strip(), "sources": []}
        for line in lines[1:]:
            m = re.match(r"-\s*([^:]+):\s*(.*)", line.strip())
            if not m:
                continue
            key, value = m.group(1).strip().lower(), m.group(2).strip()
            if key == "language":
                q["language"] = value
            elif key == "type":
                q["type"] = value
            elif key == "question":
                q["question"] = value
            elif key == "source url" and value.startswith("http"):
                q["sources"].append(value)
        questions.append(q)
    return questions


def report(title: str, hits: dict[str, list[bool]]) -> None:
    """Print recall per group, e.g. {"VI": [True, False, ...], "EN": [...]}."""
    print(f"\n{title}")
    for group, results in sorted(hits.items()):
        print(f"  {group:15} {sum(results)}/{len(results)} = {sum(results) / len(results):.2f}")


if __name__ == "__main__":
    questions = load_questions(QUESTIONS_FILE)
    model = load_model()
    t0 = time.perf_counter()
    chunks, vectors = build_index(model)
    index_seconds = time.perf_counter() - t0
    print(f"indexing: len(chunks)={len(chunks)} chunks in {index_seconds:.1f}s")

    all_hits: list[bool] = []
    by_language: dict[str, list[bool]] = defaultdict(list)
    by_type: dict[str, list[bool]] = defaultdict(list)

    for q in questions:
        if not q["sources"]:
            continue

        results = search(q["question"], model, chunks, vectors, k=K)
        result_urls = {chunk["url"] for _, chunk in results}

        hit = any(source in result_urls for source in q["sources"])

        all_hits.append(hit)
        by_language[q["language"]].append(hit)
        by_type[q["type"]].append(hit)
        if not hit:
            print(f"MISS {q['id']} [{q['language']}] {q['question']}")
            print(f"  expected: {q['sources']}")
            print(f"  got: {result_urls}")

    print(f"\nRecall@{K}: {sum(all_hits)}/{len(all_hits)} = {sum(all_hits) / len(all_hits):.2f}")
    report("By language", by_language)
    report("By type", by_type)