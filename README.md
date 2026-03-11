# InsightEngine — Peer-Review Agent

Source verification and fact-checking for student-shared notes. A multi-agent system where three personas (The Skeptic, The Academic, The Peer) debate the accuracy of notes and produce a consensus verdict.

## Prerequisites

- **Docker & Docker Compose** (for running the full stack)
- For local development: **Node 18+**, **uv** (Python package manager), **Python 3.11+**

## Quick start (Docker)

1. Copy environment file and set your Gemini API key:
   ```bash
   cp .env.example .env
   # Edit .env: set GEMINI_API_KEY and VITE_API_URL (e.g. http://localhost:8000)
   ```

2. Build and run:
   ```bash
   docker compose up --build
   ```

3. Open the frontend at `http://localhost:5173` (or the port set by `FRONTEND_PORT`). The API is at `http://localhost:8000`.  
   For Docker, keep `VITE_API_URL=http://localhost:8000` in `.env` so the browser can reach the backend.

## Local development

### Backend

```bash
cd backend
uv sync
# Set GEMINI_API_KEY in .env or environment
uv run uvicorn app.main:app --host 0.0.0.0 --reload
```

API: `http://localhost:8000`. Docs: `http://localhost:8000/docs`.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend: `http://localhost:5173`. Set `VITE_API_URL=http://localhost:8000` in `.env` if needed.

## API

- **POST /api/review** — Submit note content for review.

**Request body:**
```json
{
  "content": "Your note text here...",
  "subject_or_topic": "Biology"
}
```

**Response:** Debate result with three persona assessments (Skeptic, Academic, Peer) and consensus verdict, explanation, and optional score.

Example with curl:
```bash
curl -X POST http://localhost:8000/api/review \
  -H "Content-Type: application/json" \
  -d '{"content":"Photosynthesis converts light into chemical energy.","subject_or_topic":"Biology"}'
```

## Environment variables

| Variable         | Description                    | Required | Example                |
|------------------|--------------------------------|----------|------------------------|
| GEMINI_API_KEY   | Google Gemini API key          | Yes      | (from AI Studio)       |
| GEMINI_MODEL     | Gemini model name              | No       | gemini-1.5-flash       |
| VITE_API_URL     | Backend URL for frontend       | No       | http://localhost:8000  |
| LOG_LEVEL        | Logging level                  | No       | INFO                   |
| CORS_ORIGINS     | Allowed CORS origins           | No       | http://localhost:5173  |
| BACKEND_PORT     | Backend port                   | No       | 8000                   |
| FRONTEND_PORT    | Frontend port                  | No       | 5173                   |
