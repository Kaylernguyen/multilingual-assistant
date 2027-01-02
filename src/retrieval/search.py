"""Embedding search over all chunks (baseline: multilingual-e5-small + numpy).

Run from the repo root:
    .venv/Scripts/python -m src.retrieval.search
"""

import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer

from src.retrieval import chunker
from src.retrieval.chunker import RAW_DIR, ROOT, chunk_page, load_page

INDEX_DIR = ROOT / "data" / "index"  # cache of built indexes (gitignored)

# each model's settings. e5 needs "query:"/"passage:" labels, bge3 uses none.
MODELs = {
    "e5-small": {
        "name": "intfloat/multilingual-e5-small",
        "query_prefix": "query: ",
        "passage_prefix": "passage: ",
    },
    "bge-m3": {
        "name": "BAAI/bge-m3",
        "query_prefix": "",
        "passage_prefix": "",
    },
}

ACTIVE = "bge-m3" # switch the model here.

MODEL_NAME = MODELs[ACTIVE]["name"]
QUERY_PREFIX = MODELs[ACTIVE]["query_prefix"]
PASSAGE_PREFIX = MODELs[ACTIVE]["passage_prefix"]


def load_model() -> SentenceTransformer:
    """First call downloads the model (~470 MB); after that it loads from cache."""
    return SentenceTransformer(MODEL_NAME)


def load_cache(vec_file: Path, meta_file: Path, raw_files: list[Path]) -> tuple[list[dict], np.ndarray] | None:
    """Return (chunks, vectors) from the cache, or None if it is missing or stale."""
    if not (vec_file.exists() and meta_file.exists()):
        return None

    # Stale if a page or the chunker changed after the cache was written.
    cache_time = min(vec_file.stat().st_mtime, meta_file.stat().st_mtime)
    inputs = raw_files + [Path(chunker.__file__)]
    if any(p.stat().st_mtime > cache_time for p in inputs):
        return None

    meta = json.loads(meta_file.read_text(encoding="utf-8"))
    # Stale if a page was added or deleted (deleting doesn't make anything newer).
    if meta["files"] != [p.name for p in raw_files]:
        return None

    vectors = np.load(vec_file)
    if len(meta["chunks"]) != len(vectors):  # half-written cache
        return None
    return meta["chunks"], vectors


def build_index(model: SentenceTransformer, size: int = 500, overlap: int = 100) -> tuple[list[dict], np.ndarray]:
    """Chunk every page in data/raw/ and embed all chunks, using the cache in data/index/ when it is fresh.

    The cache is keyed by ACTIVE model + size + overlap. It is rebuilt when a page in data/raw/
    or chunker.py is newer than the cache, or a page was added or deleted.

    Returns (chunks, vectors) where vectors[i] is the embedding of chunks[i].
    """
    raw_files = sorted(RAW_DIR.glob("*.json"))
    key = f"{ACTIVE}_{size}_{overlap}"
    vec_file = INDEX_DIR / f"{key}.npy"
    meta_file = INDEX_DIR / f"{key}.json"

    cached = load_cache(vec_file, meta_file, raw_files)
    if cached is not None:
        print("index: loaded from cache")
        return cached

    chunks: list[dict] = []

    for json_file in raw_files:
        page = load_page(json_file.name)
        page_chunks = chunk_page(page, size=size, overlap=overlap)
        chunks.extend(page_chunks)

    texts = [PASSAGE_PREFIX + chunk["text"] for chunk in chunks]

    vectors = model.encode(texts, normalize_embeddings=True)

    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    np.save(vec_file, vectors)
    meta = {"files": [p.name for p in raw_files], "chunks": chunks}
    meta_file.write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    print("index: built and cached")

    return chunks, vectors


def search(question: str, model: SentenceTransformer, chunks: list[dict], vectors: np.ndarray, k: int = 5) -> list[tuple[float, dict]]:
    """Return the top-k (score, chunk) pairs for a question, best first."""
    results: list[tuple[float, dict]] = []

    question_vector = model.encode(QUERY_PREFIX + question, normalize_embeddings=True)

    scores = vectors @ question_vector

    ranked = np.argsort(scores)[::-1] # all chunk indices, best first
    seen_urls = set()

    for i in ranked:
        url = chunks[i]["url"]
        if url in seen_urls:
            continue
        results.append((float(scores[i]), chunks[i]))
        seen_urls.add(url)
        if len(results) >= k:
            break

    return results


if __name__ == "__main__":
    model = load_model()
    chunks, vectors = build_index(model)
    print(f"{len(chunks)} chunks, vectors shape {vectors.shape}")  # expect about (200, 384)

    for q in ["Làm sao để đăng ký Medicare?", "How many hours can international students work?"]:
        print(f"\nQ: {q}")
        for score, chunk in search(q, model, chunks, vectors):
            print(f"  {score:.3f}  {chunk['url']}")
