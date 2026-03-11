"""Orchestrates the three personas and the judge step."""

import asyncio

from app.agents.academic import run_academic
from app.agents.base import AgentOutput
from app.agents.peer import run_peer
from app.agents.skeptic import run_skeptic
from app.llm.client import complete
from app.schemas import PersonaResult, ReviewResponse

JUDGE_SYSTEM = """You are the final judge in a peer-review panel. You receive three assessments of the same student notes (The Skeptic, The Academic, The Peer).
Your task: Produce a single consensus.
Output exactly in this format:
VERDICT: [one of: reliable | needs revision | unreliable]
EXPLANATION: [1-2 sentences]
SCORE: [number from 0 to 100, integer]"""


async def _run_judge(persona_outputs: list[AgentOutput]) -> tuple[str, str, float | None]:
    summary = "\n\n".join(
        f"**{p.name}**: Verdict: {p.verdict}\nReasoning: {p.reasoning}"
        for p in persona_outputs
    )
    user = f"Assessments:\n{summary}\n\nProvide consensus VERDICT, EXPLANATION, and SCORE."
    raw = await complete(JUDGE_SYSTEM, user)
    verdict = "needs revision"
    explanation = raw
    score: float | None = None
    for line in raw.split("\n"):
        line = line.strip()
        if line.upper().startswith("VERDICT:"):
            verdict = line.split(":", 1)[1].strip().lower()
            if "reliable" in verdict:
                verdict = "reliable"
            elif "unreliable" in verdict:
                verdict = "unreliable"
            else:
                verdict = "needs revision"
        elif line.upper().startswith("EXPLANATION:"):
            explanation = line.split(":", 1)[1].strip()
        elif line.upper().startswith("SCORE:"):
            try:
                score = float(line.split(":", 1)[1].strip().split()[0])
            except (ValueError, IndexError):
                pass
    return verdict, explanation, score


async def run_debate(content: str, subject_or_topic: str | None = None) -> ReviewResponse:
    """Run all three agents in parallel, then judge. Return structured response."""
    skeptic, academic, peer = await asyncio.gather(
        run_skeptic(content, subject_or_topic),
        run_academic(content, subject_or_topic),
        run_peer(content, subject_or_topic),
    )
    personas_list = [skeptic, academic, peer]
    consensus_verdict, consensus_explanation, score = await _run_judge(personas_list)
    return ReviewResponse(
        personas=[PersonaResult(**p.to_dict()) for p in personas_list],
        consensus_verdict=consensus_verdict,
        consensus_explanation=consensus_explanation,
        score=score,
    )
