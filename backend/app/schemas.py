"""Request/response schemas for the review API."""

from pydantic import BaseModel, Field


class ReviewRequest(BaseModel):
    content: str = Field(..., min_length=1, description="Note text to review")
    subject_or_topic: str | None = Field(None, description="Optional subject or topic context")


class PersonaResult(BaseModel):
    name: str
    verdict: str
    reasoning: str
    confidence: str | None = None
    suggested_corrections: list[str] | None = None


class ReviewResponse(BaseModel):
    personas: list[PersonaResult]
    consensus_verdict: str
    consensus_explanation: str
    score: float | None = None
