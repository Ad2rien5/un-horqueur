from types import SimpleNamespace

import pytest

from src.ai_checker import AICheckError, analyze_morse
from src.config import MorseConfig
from src.morse_decoder import decode_segments, morse_to_text


def test_morse_to_text_words_and_unknown():
    assert morse_to_text(".... .. / -.-.-.-.-") == "HI ?"


def test_decode_segments_letters_and_words():
    dot = 0.1
    # "E" (.) then word gap then "T" (-)
    segs = [(True, dot), (False, dot * 7), (True, dot * 3)]
    assert decode_segments(segs, MorseConfig()) == ". / -"


class FakeClient:
    def __init__(self):
        block = SimpleNamespace(type="text", text="COHERENT")
        self.messages = SimpleNamespace(
            create=lambda **kw: SimpleNamespace(content=[block])
        )


def test_analyze_returns_text():
    assert analyze_morse(".", "E", client=FakeClient()) == "COHERENT"


def test_analyze_rejects_empty_text():
    with pytest.raises(AICheckError):
        analyze_morse("", "  ", client=FakeClient())


def test_analyze_requires_api_key(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    with pytest.raises(AICheckError):
        analyze_morse(".", "E")
