# Migrated ask logic (light edits for package layout)
from typing import List

from groq import Groq
from huggingface_hub import InferenceClient
from qdrant_client import QdrantClient

from backend.external_qdrant.config import (
    EMBED_VECTOR_SIZE,
    GROQ_API_KEY,
    GROQ_MODEL,
    HF_API_TOKEN,
    HF_EMBED_MODEL,
    QDRANT_API_KEY,
    QDRANT_COLLECTION,
    QDRANT_URL,
)

_hf_client = InferenceClient(model=HF_EMBED_MODEL, token=HF_API_TOKEN, timeout=60)


def _pool_to_fixed(vecs):
    if isinstance(vecs, list) and len(vecs) > 0 and isinstance(vecs[0], list):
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
    return [float(x) for x in vecs]


def embed_query(text: str):
    vecs = _hf_client.feature_extraction(text)
    pooled = _pool_to_fixed(vecs)
    if len(pooled) != EMBED_VECTOR_SIZE:
        raise RuntimeError(
            f"Embedding size mismatch: got {len(pooled)} expected {EMBED_VECTOR_SIZE}"
        )
    return pooled


def retrieve(client: QdrantClient, query_vec: List[float], top_k: int = 6):
    search = client.search(
        collection_name=QDRANT_COLLECTION, query_vector=query_vec, limit=top_k
    )
    return search


def build_prompt(user_q: str, contexts):
    header = (
        "You are an internal support assistant for Ikeja Wireless.\n"
        "Prefer the CONTEXT below when answering. If the context does not clearly answer the question, "
        "you may use your general (non-sensitive) knowledge to help. Do NOT invent policy- or account-"
        "specific details. If still unsure, say so and offer to escalate.\n"
        "Be concise, step-by-step, and end with a short 'Next steps' line.\n\n"
        "CONTEXT:\n"
    )
    idx = 0
    while idx < len(contexts):
        payload = contexts[idx].payload or {}
        chunk = payload.get("text", "")
        source = payload.get("source", "unknown")
        header = header + f"[{idx + 1}] (source: {source})\n{chunk}\n\n"
        idx = idx + 1

    header = header + f"User question: {user_q}\n"
    header = header + "Final answer:"
    return header


def answer_with_groq(prompt: str) -> str:
    client = Groq(api_key=GROQ_API_KEY)
    completion = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=512,
    )
    content = completion.choices[0].message.content
    return content


def context_confidence(results, good_threshold: float = 0.35):
    best = 0.0
    count_good = 0
    i = 0
    while i < len(results):
        score = results[i].score or 0.0
        if score > best:
            best = score
        if score >= good_threshold:
            count_good = count_good + 1
        i = i + 1
    return best, count_good


# Small wrapper used by the backend route later


def ask_pipeline(question: str, top_k: int = 5):
    query_vec = embed_query(question)
    client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)
    results = retrieve(client, query_vec, top_k=top_k)

    best, count_good = context_confidence(results)
    extra_hint = ""
    if best < 0.25:
        extra_hint = "\n[Note to assistant: The provided context may be insufficient. Rely on general knowledge for generic guidance, do not invent policy details, and offer escalation if unsure.]\n"

    prompt = build_prompt(question, results) + extra_hint
    final = answer_with_groq(prompt)
    # return both answer and the sources for traceability
    sources = [r.payload.get("source", "unknown") for r in results]
    return {"answer": final, "sources": sources}
