"""Embedding search over all chunks (baseline: multilingual-e5-small + numpy).

Run from the repo root:
    .venv/Scripts/python -m src.retrieval.search
"""

import numpy as np
from sentence_transformers import SentenceTransformer

from src.retrieval.chunker import RAW_DIR, chunk_page, load_page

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

# e5 was trained with these labels. Leaving them out hurts search quality.
QUERY_PREFIX = "query: "
PASSAGE_PREFIX = "passage: "


def load_model() -> SentenceTransformer:
    """First call downloads the model (~470 MB); after that it loads from cache."""
    return SentenceTransformer(MODEL_NAME)


def build_index(model: SentenceTransformer) -> tuple[list[dict], np.ndarray]:
    """Chunk every page in data/raw/ and embed all chunks.

    Returns (chunks, vectors) where vectors[i] is the embedding of chunks[i].
    """
    chunks: list[dict] = []

    for json_file in RAW_DIR.glob("*.json"):
        page = load_page(json_file.name)
        page_chunks = chunk_page(page)
        chunks.extend(page_chunks)

    texts = [PASSAGE_PREFIX + chunk["text"] for chunk in chunks]

    vectors = model.encode(texts, normalize_embeddings=True)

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
