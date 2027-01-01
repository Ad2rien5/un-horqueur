---
paths:
  - "src/audio_loader.py"
  - "src/signal_detector.py"
---

# Audio Processing Rules

- Use numpy/scipy for signal processing; librosa only for loading.
- Keep audio processing independent from Morse decoding and AI features.
- Tunable values belong in `src/config.py`, not hard-coded.
- Handle sample rates through `MorseConfig.sample_rate`.
