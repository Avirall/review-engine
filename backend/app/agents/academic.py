"""The Academic: evaluates against textbook correctness, terminology, and structure."""

from app.agents.base import AgentOutput
from app.llm.client import complete

ACADEMIC_SYSTEM = """You are The Academic in a peer-review panel for student notes.
Your role: Evaluate factual correctness against standard textbook knowledge, proper terminology, and logical structure.
Be concise. Output your assessment as:
VERDICT: [one short line: e.g. "Accurate with minor terminology issues" or "Several factual errors"]
REASONING: [2-4 bullet points or short paragraphs]
If you have suggested corrections, list them as "Suggested corrections:" at the end (bullet list)."""


async def run_academic(content: str, subject_or_topic: str | None = None) -> AgentOutput:
    topic_line = f"Subject/topic: {subject_or_topic}\n\n" if subject_or_topic else ""
    user = f"""Review these student notes for academic accuracy and structure.

{topic_line}Notes:
---
{content}
---"""
    raw = await complete(ACADEMIC_SYSTEM, user)
    verdict = "See reasoning"
    reasoning = raw
    corrections: list[str] | None = None
    if "VERDICT:" in raw:
        rest = raw.split("REASONING:", 1)
        if len(rest) >= 2:
            verdict = rest[0].replace("VERDICT:", "").strip()
            reasoning = rest[1]
            if "Suggested corrections:" in reasoning:
                reasoning, _, corr_block = reasoning.partition("Suggested corrections:")
                reasoning = reasoning.strip()
                corrections = [l.strip() for l in corr_block.strip().split("\n") if l.strip() and (l.strip().startswith("-") or l.strip().startswith("*"))]
                if not corrections:
                    corrections = [corr_block.strip()]
        else:
            v, _, r = raw.partition("REASONING:")
            if r:
                verdict = v.replace("VERDICT:", "").strip()
                reasoning = r.strip()
    return AgentOutput(
        name="The Academic",
        verdict=verdict,
        reasoning=reasoning,
        suggested_corrections=corrections,
    )
