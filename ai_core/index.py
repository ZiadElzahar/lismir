"""Turn chunks into vectors and store them."""
import json
import numpy as np
from sentence_transformers import SentenceTransformer
from splitter import chunk_repo

model = SentenceTransformer("all-MiniLM-L6-v2")  # small + fast

def build_index(repo_path: str, save_to: str = "index.json"):
    chunks = chunk_repo(repo_path)
    texts = [
        f"{c['symbol']} ({c['type']}): {c.get('docstring','')} \n{c['code'][:500]}"
        for c in chunks
    ]
    embeddings = model.encode(texts, show_progress_bar=True)

    data = {
        "chunks": chunks,
        "vectors": np.array(embeddings).tolist(),
    }
    with open(save_to, "w", encoding="utf-8") as f:
        json.dump(data, f)
    print(f"✅ Indexed {len(chunks)} chunks → {save_to}")
    return data

if __name__ == "__main__":
    build_index(".")   # index this repo