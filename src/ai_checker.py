"""Optional Claude API check of a decoded Morse message.

This module never modifies the decoded text: it only produces a report.
"""

import os

import anthropic

MODEL = "claude-sonnet-4-5"
MAX_TOKENS = 500

SYSTEM_PROMPT = (
    "You review text decoded automatically from Morse audio. "
    "'?' marks an unknown Morse sequence. Never rewrite the message "
    "silently: only report problems."
)


class AICheckError(Exception):
    """Raised when the AI check cannot be completed."""


def build_prompt(morse: str, text: str) -> str:
    """Build the user prompt from the raw Morse and the decoded text."""
    return (
        f"Morse notation:\n{morse}\n\n"
        f"Decoded text:\n{text}\n\n"
        "1. Identify the passages that are likely decoding errors "
        "(quote them).\n"
        "2. Explain any ambiguity (e.g. E/I/S confusions, '?' symbols).\n"
        "3. Give a one-line verdict: COHERENT or SUSPICIOUS."
    )


def analyze_morse(morse: str, text: str, client=None) -> str:
    """Ask Claude whether the decoded text is coherent.

    Raises AICheckError if the key is missing, the input is empty or the
    API call fails, so the caller can keep the normal decoding result.
    """
    if not text.strip():
        raise AICheckError("Nothing to analyze: decoded text is empty.")

    if client is None:
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            raise AICheckError("ANTHROPIC_API_KEY is not set.")
        client = anthropic.Anthropic(api_key=api_key, timeout=30.0)

    try:
        response = client.messages.create(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": build_prompt(morse, text)}],
        )
    except anthropic.APIError as error:
        raise AICheckError(f"Claude API error: {error}") from error

    parts = [b.text for b in response.content if b.type == "text"]
    if not parts:
        raise AICheckError("Claude returned no text.")
    return "\n".join(parts)
