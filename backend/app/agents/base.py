"""Base types for agent outputs."""

from dataclasses import dataclass
from typing import Any


@dataclass
class AgentOutput:
    name: str
    verdict: str
    reasoning: str
    confidence: str | None = None
    suggested_corrections: list[str] | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "verdict": self.verdict,
            "reasoning": self.reasoning,
            "confidence": self.confidence,
            "suggested_corrections": self.suggested_corrections,
        }
