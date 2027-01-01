---
paths:
  - "src/morse_table.py"
  - "src/morse_decoder.py"
---

# Morse Encoding Rules

- `src/morse_table.py` is protected by a hook; changes must be made by a human
  together with test updates.
- Unknown sequences decode to `?`; never guess silently.
- Letters are separated by a space, words by ` / `.
