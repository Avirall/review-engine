"""Review router: POST /review for note fact-checking."""

from fastapi import APIRouter, HTTPException

from app.schemas import ReviewRequest, ReviewResponse
from app.services.debate_orchestrator import run_debate

router = APIRouter()


@router.post("/review", response_model=ReviewResponse)
async def review_notes(request: ReviewRequest) -> ReviewResponse:
    """
    Submit note content for peer-review. Returns debate from three agent personas
    (Skeptic, Academic, Peer) and a consensus verdict.
    """
    try:
        return await run_debate(
            content=request.content,
            subject_or_topic=request.subject_or_topic,
        )
    except ValueError as e:
        if "GEMINI_API_KEY" in str(e):
            raise HTTPException(
                status_code=503,
                detail="Review service is not configured (missing API key).",
            ) from e
        raise HTTPException(status_code=400, detail=str(e)) from e
    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail="Review service temporarily unavailable.",
        ) from e
