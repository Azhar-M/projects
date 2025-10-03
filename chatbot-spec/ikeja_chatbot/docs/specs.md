# Project: Internal Support Chatbot (MVP)

## Goal
A local-first scaffold that serves:
- Backend API with FastAPI
- Frontend with Vanilla JS and HTML
- MySQL connectivity (no ORM), raw SQL with parameter dicts
- Basic pages: Home, Ask, Admin Ingest

## Tech Stack
- Python 3.11, FastAPI, uvicorn, mysql-connector-python
- Vanilla JS (Tailwind optional)
- Testing: pytest (backend), vitest (frontend)

## Folder Map (authoritative)
- backend/
  - app/main.py
  - app/routers/health.py, ask.py, ingest.py
  - app/services/db.py
  - app/sql/ (SQL files if any)
  - app/config/settings.py
- frontend/
  - index.html
  - src/pages/Home.js, Ask.js, AdminIngest.js
  - src/api/client.js
- docs/specs/ (this file)
- docs/constitution.md (style rules)
- infra/docker-compose.dev.yml
- tests/
  - backend/test_health.py
  - frontend/ (vitest setup)

## Endpoints (MVP)
- GET /api/health → {"status":"ok"}
- POST /api/ask {question:string} → {"answer":string}
- POST /api/ingest {source:string, items:list} → {"success":int}

## Frontend MVP
- Home: links to Ask & Admin Ingest
- Ask: textarea + “Ask” button; calls POST /api/ask; renders answer
- Admin Ingest: file/text input; calls POST /api/ingest; shows status

## Config
- .env.example with DB creds (host, port, user, password, database)
- settings.py loads env, exposes a dict or dataclass

## Coding Rules (summarized; full in constitution)
- Simplicity over complexity
- No single-letter variable names
- No one-liners or list/loop comprehensions; use explicit loops
- Keep imports familiar; avoid unnecessary libraries

## Acceptance Criteria
- Repo boots with: `uv run uvicorn backend.app.main:app --reload` and `npm run dev` in frontend
- Health check returns 200
- Ask page sends request and displays response
- Lint/test commands exist and run
