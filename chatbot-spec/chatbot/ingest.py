import os
import csv
import json
import time
import argparse
import requests
from typing import List, Dict, Any
from huggingface_hub import InferenceClient
from qdrant_client import QdrantClient
from qdrant_client.http import models as qmodels
from config import (
    HF_API_TOKEN, HF_EMBED_MODEL, EMBED_VECTOR_SIZE,
    QDRANT_URL, QDRANT_API_KEY, QDRANT_COLLECTION
)
_hf_client = InferenceClient(model=HF_EMBED_MODEL, token=HF_API_TOKEN, timeout=60)

def _pool_to_fixed(vecs):
    # vecs is List[List[float]] (token embeddings) OR already a flat List[float]
    if isinstance(vecs, list) and len(vecs) > 0 and isinstance(vecs[0], list):
        # mean-pool over tokens
        sums = [0.0] * len(vecs[0])
        count = 0
        for token_vec in vecs:
            for i in range(len(token_vec)):
                sums[i] = sums[i] + float(token_vec[i])
            count += 1
        out = []
        for i in range(len(sums)):
            out.append(sums[i] / max(count, 1))
        return out
    # already pooled
    return [float(x) for x in vecs]

# ----------------------------
# Embedding (HF Inference)
# ----------------------------
def embed_text(text: str):
    # HF client handles the correct route & payload
    vecs = _hf_client.feature_extraction(text)
    pooled = _pool_to_fixed(vecs)
    if len(pooled) != EMBED_VECTOR_SIZE:
        raise RuntimeError(f"Embedding size mismatch: got {len(pooled)} expected {EMBED_VECTOR_SIZE}")
    return pooled

# ----------------------------
# Simple chunking utilities
# ----------------------------
def load_txt(path: str) -> List[str]:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    return chunk_text(text)

def load_md(path: str) -> List[str]:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    return chunk_text(text)

def load_csv_faq(path: str) -> List[Dict[str, Any]]:
    rows = []
    with open(path, "r", encoding="utf-8", errors="ignore", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    chunks = []
    for row in rows:
        question = row.get("question", "")
        answer = row.get("answer", "")
        source = row.get("source", "faq.csv")
        combined = question + "\n\n" + answer
        for ch in chunk_text(combined):
            chunks.append({"text": ch, "source": source, "title": question})
    return chunks

def chunk_text(text: str, max_chars: int = 1200, overlap: int = 200) -> List[str]:
    # paragraph-aware splitter with overlap
    paragraphs = text.split("\n\n")
    merged = []
    current = ""

    i = 0
    while i < len(paragraphs):
        p = paragraphs[i].strip()
        if len(current) == 0:
            current = p
        else:
            if len(current) + 2 + len(p) <= max_chars:
                current = current + "\n\n" + p
            else:
                merged.append(current)
                current = p
        i = i + 1

    if len(current) > 0:
        merged.append(current)

    # add overlap by concatenating tail/head slices
    final_chunks = []
    j = 0
    while j < len(merged):
        piece = merged[j]
        if j > 0:
            tail = merged[j - 1]
            if len(tail) > overlap:
                piece = tail[-overlap:] + "\n" + piece
        final_chunks.append(piece)
        j = j + 1

    return final_chunks

# ----------------------------
# Upsert into Qdrant
# ----------------------------
def upsert_chunks(client: QdrantClient, chunks: List[Dict[str, Any]]):
    points = []
    idx = 0
    while idx < len(chunks):
        item = chunks[idx]
        text = item["text"]
        vector = embed_text(text)
        if len(vector) != EMBED_VECTOR_SIZE:
            raise RuntimeError("Embedding size mismatch.")

        payload = {
            "text": text,
            "source": item.get("source", "unknown"),
            "title": item.get("title", None),
            "tags": item.get("tags", []),
        }

        point = qmodels.PointStruct(
            id=int(time.time() * 1000) + idx,
            vector=vector,
            payload=payload
        )
        points.append(point)
        idx = idx + 1

        # flush in small batches to avoid large payloads
        if len(points) >= 64:
            client.upsert(collection_name=QDRANT_COLLECTION, points=points)
            points = []

    if len(points) > 0:
        client.upsert(collection_name=QDRANT_COLLECTION, points=points)

def build_ingest_list(data_dir: str) -> List[Dict[str, Any]]:
    items = []
    for root, dirs, files in os.walk(data_dir):
        k = 0
        while k < len(files):
            name = files[k]
            path = os.path.join(root, name)
            ext = os.path.splitext(name)[1].lower()
            entry = {"path": path, "ext": ext}
            items.append(entry)
            k = k + 1
    return items

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data", help="Directory with txt/md/csv files")
    args = parser.parse_args()

    client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)
    to_process = build_ingest_list(args.data)

    total_chunks = 0
    m = 0
    while m < len(to_process):
        item = to_process[m]
        path = item["path"]
        ext = item["ext"]
        print(f"Ingesting: {path}")

        if ext == ".csv":
            chunks = load_csv_faq(path)
            upsert_chunks(client, chunks)
            total_chunks = total_chunks + len(chunks)

        elif ext == ".txt":
            texts = load_txt(path)
            wrapped = []
            n = 0
            while n < len(texts):
                wrapped.append({"text": texts[n], "source": os.path.basename(path), "title": None})
                n = n + 1
            upsert_chunks(client, wrapped)
            total_chunks = total_chunks + len(texts)

        elif ext == ".md":
            texts = load_md(path)
            wrapped = []
            n = 0
            while n < len(texts):
                wrapped.append({"text": texts[n], "source": os.path.basename(path), "title": None})
                n = n + 1
            upsert_chunks(client, wrapped)
            total_chunks = total_chunks + len(texts)

        else:
            print(f"Skipped unsupported file: {path}")

        m = m + 1

    print(f"Done. Upserted approximately {total_chunks} chunks into '{QDRANT_COLLECTION}'.")

if __name__ == "__main__":
    main()
