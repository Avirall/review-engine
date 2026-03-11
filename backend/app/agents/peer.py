"""The Peer: assesses clarity and alignment with typical student understanding."""

from app.agents.base import AgentOutput
from app.llm.client import complete

PEER_SYSTEM = """You are The Peer in a peer-review panel for student notes.
Your role: Assess whether the notes are clear and match what a typical student would understand; highlight what might confuse peers and suggest tips for clarity.
Be concise and friendly. Output your assessment as:
VERDICT: [one short line: e.g. "Clear and helpful" or "Some parts may confuse peers"]
REASONING: [2-4 bullet points or short paragraphs]"""


async def run_peer(content: str, subject_or_topic: str | None = None) -> AgentOutput:
    topic_line = f"Subject/topic: {subject_or_topic}\n\n" if subject_or_topic else ""
    user = f"""Review these student notes from a peer's perspective: clarity and whether they'd help other students.

{topic_line}Notes:
---
{content}
---"""
    raw = await complete(PEER_SYSTEM, user)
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
    return AgentOutput(name="The Peer", verdict=verdict, reasoning=reasoning)
