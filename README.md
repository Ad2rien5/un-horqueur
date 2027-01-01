Morse Detector

A Python application that detects Morse code transmitted through an audio file and converts it into Morse notation or readable text.

Installation
bash
pip install -r requirement.txt

Usage
1. Display Morse notation
bash
python -m src.main audio.wav --format morse


Example output:

text
.... . .-.. .-.. --- / .-- --- .-. .-.. -..

2. Display decoded text
bash
python -m src.main audio.wav --format text


Example output:

text
HELLO WORLD

3. Display both
bash
python -m src.main audio.wav --format both

4. Specify tone frequency

Default frequency is 700 Hz.

bash
python -m src.main audio.wav --format both --frequency 600

5. AI coherence check (Claude API)

Set `ANTHROPIC_API_KEY` in your environment (never commit it), then:

bash
python -m src.main audio.wav --format both --check

Claude reviews the decoded text and reports suspicious passages. It never changes the decoded output; if the key is missing or the API fails, a warning is printed and the normal result is kept.

Claude Code setup

`CLAUDE.md`, `.claude/` (skill, subagent, rules, hooks) and `scripts/protect_morse_mapping.py` configure Claude Code for this repo. See DESIGN.md, DEMO.md and REFLECTION.md. Run tests with `python -m pytest -q`.

Supported audio formats
WAV
MP3
FLAC
OGG
How it works
Load and normalize the audio.
Apply a bandpass filter around the expected Morse frequency.
Calculate the signal envelope.
Detect active tones and silence periods.
Estimate the basic Morse timing unit.
Classify short and long tones as dots and dashes.
Identify letter and word boundaries.
Translate Morse notation into readable text.
Limitations

The initial implementation works best with:

Relatively clean audio.
Consistent transmission speed.
A reasonably stable tone frequency.
Limited background interference.

Detection parameters can be adjusted in config.py.