# archived ingest script (copied from original project)
import argparse
import csv
import os
import time

from backend.external_qdrant.config import (
    EMBED_VECTOR_SIZE,
    HF_API_TOKEN,
    HF_EMBED_MODEL,
    QDRANT_API_KEY,
    QDRANT_COLLECTION,
    QDRANT_URL,
)

# Note: this archived copy is for reference. Use the active version in ../ingest.py

if __name__ == "__main__":
    print(
        "This is an archived script. Use backend/external_qdrant/ingest.py for the live version."
    )
