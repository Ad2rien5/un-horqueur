# CLAUDE.md

## Project overview
Morse Detector: a Python CLI that detects Morse code in an audio file, outputs
Morse notation and decoded text, and can ask the Claude API to check the result.

## Architecture (`src/`)
- `main.py` — CLI entry point (`python -m src.main <audio> [--format] [--frequency] [--check]`)
- `audio_loader.py` — load/normalize audio (librosa)
- `signal_detector.py` — bandpass, envelope, tone/silence segments
- `morse_decoder.py` — segments -> Morse notation -> text
- `morse_table.py` — Morse mapping (protected)
- `config.py` — `MorseConfig` detection parameters
- `ai_checker.py` — Claude API coherence check (report only)
- `tests/` — pytest; `scripts/` — hook scripts; `.claude/` — skill, agent, rules, hooks

## Conventions
- Python 3.11+, PEP8, type hints and docstrings on public functions.
- Imports use the `src.` package prefix; run everything from the repo root.
- Small reusable functions; no new dependencies without need.

## Testing
- `python -m pytest -q` (also run automatically by a PostToolUse hook).
- Tests never call the real API; inject a fake client.

## Rules
- Never edit `src/morse_table.py` (blocked by the PreToolUse hook).
- Keep audio processing independent from AI features.
- The AI check must never alter decoded output and must fail gracefully.
- `ANTHROPIC_API_KEY` comes from the environment; never commit keys.
