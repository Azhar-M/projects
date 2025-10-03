# archived ingest script (copied from original project)
import os
import csv
import time
import argparse
from backend.external_qdrant.config import (
    HF_API_TOKEN, HF_EMBED_MODEL, EMBED_VECTOR_SIZE,
    QDRANT_URL, QDRANT_API_KEY, QDRANT_COLLECTION
)

# Note: this archived copy is for reference. Use the active version in ../ingest.py

if __name__ == '__main__':
    print('This is an archived script. Use backend/external_qdrant/ingest.py for the live version.')
