import sys
from qdrant_client import QdrantClient
from qdrant_client.http import models as qmodels
from backend.external_qdrant.config import QDRANT_URL, QDRANT_API_KEY, QDRANT_COLLECTION, EMBED_VECTOR_SIZE


def main():
    client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)

    collections = client.get_collections()
    exists = False
    for c in collections.collections:
        if c.name == QDRANT_COLLECTION:
            exists = True
            break

    if exists is True:
        print(f"Collection '{QDRANT_COLLECTION}' already exists.")
        return

    vectors_config = qmodels.VectorParams(
        size=EMBED_VECTOR_SIZE,
        distance=qmodels.Distance.COSINE
    )

    client.create_collection(
        collection_name=QDRANT_COLLECTION,
        vectors_config=vectors_config
    )
    print(f"Created collection '{QDRANT_COLLECTION}' with size={EMBED_VECTOR_SIZE} and distance=COSINE.")


if __name__ == "__main__":
    main()
