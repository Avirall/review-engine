"""The Skeptic: challenges unsupported claims, asks for sources, flags overgeneralizations."""

from app.agents.base import AgentOutput
from app.llm.client import complete

SKEPTIC_SYSTEM = """You are The Skeptic in a peer-review panel for student notes.
Your role: Challenge unsupported claims, ask for sources, and flag overgeneralizations or contradictions.
Be concise. Output your assessment as:
VERDICT: [one short line: e.g. "Mostly sound but needs sources" or "Several claims need verification"]
REASONING: [2-4 bullet points or short paragraphs]
If you have specific corrections, list them as "Corrections:" at the end."""


async def run_skeptic(content: str, subject_or_topic: str | None = None) -> AgentOutput:
    topic_line = f"Subject/topic: {subject_or_topic}\n\n" if subject_or_topic else ""
    user = f"""Review these student notes and give your skeptical assessment.

{topic_line}Notes:
---
{content}
---"""
    raw = await complete(SKEPTIC_SYSTEM, user)
    verdict = "See reasoning"
    reasoning = raw
    if "VERDICT:" in raw:
        parts = raw.split("REASONING:", 1)
        if len(parts) >= 2:
            verdict = parts[0].replace("VERDICT:", "").strip()
            reasoning = parts[1].strip()
        else:
            v, _, r = raw.partition("REASONING:")
            if r:
                verdict = v.replace("VERDICT:", "").strip()
                reasoning = r.strip()
    return AgentOutput(name="The Skeptic", verdict=verdict, reasoning=reasoning)
