from fastapi import HTTPException
from groq import Groq

from ..config import settings

client = Groq(api_key=settings.GROQ_API_KEY.strip())


class LLMQuotaError(RuntimeError):
    pass


def generate_text(prompt: str) -> str:
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
        )
        content = response.choices[0].message.content or ""
        return content.strip()
    except Exception as exc:
        error_text = str(exc).lower()
        status_code = getattr(exc, "status_code", None)

        if status_code == 429 or "rate limit" in error_text or "429" in error_text:
            raise LLMQuotaError(
                "AI service rate limit reached. Please try again in a minute."
            ) from exc

        raise HTTPException(
            status_code=503,
            detail="AI service is temporarily unavailable. Please try again shortly."
        ) from exc