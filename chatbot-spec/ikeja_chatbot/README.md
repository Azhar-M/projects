# Internal Support Chatbot (MVP)

Short scaffold that runs a FastAPI backend and a vanilla JS frontend

How to run (backend)

1. Create a virtualenv and install backend requirements:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -r backend/requirements.txt
```

2. Run the backend:

```powershell
uvicorn backend.app.main:app --reload
```

Frontend (simple static server — no npm required):

```powershell
cd frontend
python -m http.server 5173 --directory .
```

Acceptance criteria

- Health check: GET /api/health -> {"status":"ok"}
- POST /api/ask works (echo placeholder)
- POST /api/ingest returns inserted count
