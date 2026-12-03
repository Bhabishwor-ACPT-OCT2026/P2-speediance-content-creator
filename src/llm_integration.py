from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv
from openai import APIConnectionError, APIError, APITimeoutError, OpenAI, RateLimitError

load_dotenv(Path(__file__).resolve().parent.parent / ".env")


class LLMIntegrationError(RuntimeError):
    """Raised when an LLM request fails due to configuration, limits, or network issues."""


def generate_content(
    system_prompt: str,
    user_prompt: str,
    temperature: float = 0.7,
    model: str = "gpt-4o-mini",
) -> str:
    """Send system and user prompts to the LLM and return the generated text."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or not api_key.strip():
        raise LLMIntegrationError(
            "Missing OPENAI_API_KEY. Set it in your .env file before calling generate_content()."
        )

    try:
        client = OpenAI(api_key=api_key.strip(), timeout=30.0)
        response = client.chat.completions.create(
            model=model,
            temperature=temperature,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        content = response.choices[0].message.content
        if not content or not content.strip():
            raise LLMIntegrationError("LLM returned an empty response.")
        return content.strip()
    except RateLimitError as exc:
        raise LLMIntegrationError("OpenAI rate limit or quota exceeded. Wait briefly and retry.") from exc
    except APITimeoutError as exc:
        raise LLMIntegrationError("Request to LLM API timed out. Check your network and retry.") from exc
    except APIConnectionError as exc:
        raise LLMIntegrationError("Could not connect to LLM API. Check internet connectivity.") from exc
    except APIError as exc:
        raise LLMIntegrationError(f"LLM API error: {exc.message}") from exc
    except LLMIntegrationError:
        raise
    except Exception as exc:
        raise LLMIntegrationError(f"Unexpected error during LLM generation: {exc}") from exc


if __name__ == "__main__":
    # 5-second smoke test from project root: python -m src.llm_integration
    reply = generate_content(
        system_prompt="You are a concise assistant.",
        user_prompt="Reply with 'API OK' and one short sentence confirming readiness.",
        temperature=0.2,
    )
    print(reply)