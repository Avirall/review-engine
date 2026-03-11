"""Configurable LLM client (Gemini). Abstract interface for completions."""

from app.config import settings

# Lazy init to avoid import-time API key requirement
_gen_model = None


def _get_model():
    global _gen_model
    if _gen_model is None:
        import google.generativeai as genai
        if not settings.gemini_api_key:
            raise ValueError("GEMINI_API_KEY is not set")
        genai.configure(api_key=settings.gemini_api_key)
        _gen_model = genai.GenerativeModel(settings.gemini_model)
    return _gen_model


async def complete(system_prompt: str, user_prompt: str) -> str:
    """
    Run a single completion with system + user message.
    Returns the model's text response.
    """
    model = _get_model()
    # Gemini API is sync; run in thread to keep async
    import asyncio
    loop = asyncio.get_event_loop()
    response = await loop.run_in_executor(
        None,
        lambda: model.generate_content(
            f"{system_prompt}\n\n{user_prompt}"
        ),
    )
    if not response:
        return ""
    try:
        text = response.text
    except Exception:
        return ""
    return (text or "").strip()
