"""Fixed-size chunking (baseline, strategy A).

Run from the repo root to test on 3 pages:
    .venv/Scripts/python -m src.retrieval.chunker
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "data" / "raw"


def load_page(filename: str) -> dict:
    """Read one page JSON from data/raw/."""
    return json.loads((RAW_DIR / filename).read_text(encoding="utf-8"))


def chunk_page(page: dict, size: int = 500, overlap: int = 100) -> list[dict]:
    """Split page["text"] into overlapping windows of about `size` characters.

    Returns a list of dicts: {"chunk_id", "url", "title", "text"}
    where "text" starts with the page title on its own line.
    """
    text = page["text"]
    title = page.get("title", "")
    step = size - overlap  # how far the window moves each time
    chunks = []

    if step <= 0:
        raise ValueError("Overlap must be smaller than size.")
    start = 0
    i = 0
    while start < len(text):
        end = start + size
        piece = text[start:end]
        if end < len(text):
            last_space = piece.rfind(" ")
            if last_space != -1:
                end = start + last_space
                piece = text[start:end]
        chunk_id = f'{page["url"]}#{i}'
        chunks.append({
            "chunk_id": chunk_id,
            "url": page["url"],
            "title": title,
            "text": title + "\n" + piece.strip()
        })
        if end >= len(text):
            break
        start += step
        next_space = text.find(" ", start)
        if next_space != -1:
            start = next_space + 1
        i += 1
    

    return chunks


if __name__ == "__main__":
    test_files = [
        "my.gov.au_en_create-account.json",
        "servicesaustralia.gov.au_enrolling-medicare_context_60092.json",
        "servicesaustralia.gov.au_how-to-claim-youth-allowance-for-students-and-apprentices_context_43916.json",
    ]
    for name in test_files:
        page = load_page(name)
        chunks = chunk_page(page)
        print(f"{name[:50]:50}  {len(page['text']):>6} chars -> {len(chunks)} chunks")

    # Check the overlap: the end of chunk 0 should reappear at the start of chunk 1.
    medicare = chunk_page(load_page(test_files[1]))
    if len(medicare) >= 2:
        print("\n--- chunk 0 ---\n" + medicare[0]["text"])
        print("\n--- chunk 1 ---\n" + medicare[1]["text"])
