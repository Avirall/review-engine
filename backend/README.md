# InsightEngine Backend

FastAPI service for the peer-review agent. See the root [README](../README.md) for setup.

- **Local run:** `uv sync` then `uv run uvicorn app.main:app --host 0.0.0.0 --reload`
- **Reproducible Docker builds:** Run `uv sync` locally once and commit `uv.lock`; then in the Dockerfile you can use `uv sync --frozen` for pinned installs.
