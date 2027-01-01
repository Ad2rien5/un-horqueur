---
paths:
  - "tests/**/*.py"
  - "src/ai_checker.py"
---

# Testing Rules

- Use pytest; run `python -m pytest -q` from the repo root.
- Never call the real Claude API in tests: inject a fake `client` into `analyze_morse`.
- Every new decoding or AI feature needs a test.
