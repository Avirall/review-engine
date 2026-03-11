"""InsightEngine FastAPI application."""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers import review

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield


app = FastAPI(
    title="InsightEngine",
    description="Peer-Review Agent: Source verification and fact-checking for student notes",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(review.router, prefix="/api", tags=["review"])


@app.get("/health")
async def health():
    return {"status": "ok"}
