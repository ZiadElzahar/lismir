"""Semantic search: user query → best matching chunks."""
import json
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def load_index(path: str = "index.json"):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return data["chunks"], np.array(data["vectors"])

def search(query: str, top_k: int = 3):
    chunks, vectors = load_index()
    query_vec = model.encode([query])[0]

    # cosine similarity
    scores = vectors @ query_vec / (np.linalg.norm(vectors, axis=1) * np.linalg.norm(query_vec))
    top_idx = np.argsort(scores)[::-1][:top_k]

    results = []
    for i in top_idx:
        c = chunks[i]
        results.append({
            "score": round(float(scores[i]), 3),
            "file": c["file"],
            "symbol": c["symbol"],
            "type": c["type"],
            "docstring": c.get("docstring", ""),
        })
    return results

if __name__ == "__main__":
    for r in search("data validation"):
        print(f"{r['score']} | {r['file']} → {r['symbol']}()")