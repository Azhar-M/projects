# config.py
import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY   = os.getenv("GROQ_API_KEY")
QDRANT_URL     = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
HF_API_TOKEN   = os.getenv("HF_API_TOKEN")

# model knobs (you can tweak later)
GROQ_MODEL        = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
HF_EMBED_MODEL    = os.getenv("HF_EMBED_MODEL", "BAAI/bge-small-en-v1.5")
EMBED_VECTOR_SIZE = int(os.getenv("EMBED_VECTOR_SIZE", "384"))
QDRANT_COLLECTION = os.getenv("QDRANT_COLLECTION", "support_kb")

# simple sanity check
_required = {
    "GROQ_API_KEY": GROQ_API_KEY,
    "QDRANT_URL": QDRANT_URL,
    "QDRANT_API_KEY": QDRANT_API_KEY,
    "HF_API_TOKEN": HF_API_TOKEN,
}
_missing = []
for k, v in _required.items():
    if not v:
        _missing.append(k)
if len(_missing) > 0:
    raise RuntimeError(f"Missing env vars: {', '.join(_missing)}")
