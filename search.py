import json
from functools import lru_cache

import numpy as np
from sentence_transformers import SentenceTransformer


@lru_cache(maxsize=1)
def _model() -> SentenceTransformer:
    return SentenceTransformer("all-MiniLM-L6-v2")


def embed(text: str) -> list[float]:
    return _model().encode([text])[0].tolist()


def cosine(a: np.ndarray, b: np.ndarray) -> float:
    denom = np.linalg.norm(a) * np.linalg.norm(b)
    return float(np.dot(a, b) / denom) if denom else 0.0


def semantic_search(query: str, links: list, top_k: int = 20) -> list:
    if not links:
        return []
    q_emb = np.array(embed(query))
    scored = []
    for link in links:
        if not link.embedding:
            continue
        score = cosine(q_emb, np.array(json.loads(link.embedding)))
        scored.append((score, link))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [lnk for _, lnk in scored[:top_k]]
