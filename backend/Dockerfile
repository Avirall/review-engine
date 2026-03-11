# InsightEngine backend — FastAPI + uv
FROM python:3.12-slim

# Install uv via official installer (avoids ghcr.io pull)
ENV PATH="/root/.local/bin:$PATH"
RUN apt-get update -qq && apt-get install -y -qq curl && rm -rf /var/lib/apt/lists/* \
    && curl -LsSf https://astral.sh/uv/install.sh | sh

WORKDIR /app

# Copy dependency manifests first for layer cache
COPY pyproject.toml README.md ./
COPY app/ ./app/
# Install deps (creates uv.lock on first build; use uv sync --frozen if you commit uv.lock)
RUN uv sync --no-dev

EXPOSE 8000
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
