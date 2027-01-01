---
name: morse-decoder
description: Decode Morse audio or notation using the project's own functions, and report suspicious results
---

# Morse Decoder Skill

Use the project pipeline; never re-implement decoding logic.

1. Audio -> `src.audio_loader.load_audio` -> `src.signal_detector.detect_morse_signal`
   -> `src.morse_decoder.decode_segments` -> `src.morse_decoder.morse_to_text`.
2. Or run `python -m src.main <file> --format both` (add `--check` for the Claude review).
3. Use `src.morse_table.MORSE_CODE` as the only mapping. Letters are separated by a
   space, words by ` / `.
4. `?` in the output is an invalid sequence: report it explicitly, never guess a letter.
5. If the result looks wrong, suggest adjusting `src/config.py` (`tone_frequency`,
   `threshold_ratio`, `dash_ratio`, gap ratios) instead of editing the decoder.
