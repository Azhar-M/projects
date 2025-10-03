Migration notes for moved Qdrant / Groq / Hugging Face integration

- Migrated files moved to `backend/external_qdrant/`:
  - `config.py` -> `backend/external_qdrant/config.py`
  - `ingest.py` -> `backend/external_qdrant/ingest.py`
  - `ask.py` -> `backend/external_qdrant/ask.py`
  - `create_collection.py` remains in the original copied folder (not migrated yet)

- Secrets found in the copied `.env` file were NOT committed to the repo. I removed the `.env` from the working tree to avoid accidentally committing secrets. Please keep your local `.env` out of version control.

- Environment variables required (add to your local `.env`):
  - GROQ_API_KEY
  - QDRANT_URL
  - QDRANT_API_KEY
  - HF_API_TOKEN
  - HF_EMBED_MODEL (optional)
  - GROQ_MODEL (optional)
  - EMBED_VECTOR_SIZE (optional)
  - QDRANT_COLLECTION (optional)

- To integrate the pipeline with the FastAPI backend:
  - We will wire `backend/external_qdrant/ask.ask_pipeline` into `backend/app/routers/ask.py` so `/api/ask` calls your RAG pipeline.

- I updated `backend/requirements.txt` to include qdrant-client, huggingface-hub, groq, python-dotenv. Install in your venv before running ingest/ask.

- Large files (data/ etc.) were left in the copied folder. If you want them tracked, we should add them under `backend/data/` with clear size limits and .gitignore rules. Otherwise keep them outside the repo.

