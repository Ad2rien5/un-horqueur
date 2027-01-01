# DEMO

Walkthrough (about 6 minutes when recorded). Run everything from the repo root with `ANTHROPIC_API_KEY` set in the environment.

> The Claude outputs below are **illustrative**; replace them with your real output when you record the demo.

## 1. Baseline: decode audio (1 min)

```bash
python -m src.main samples/hello.wav --format both
```

Expected: `.... . .-.. .-.. --- / .-- --- .-. .-.. -..` and `HELLO WORLD`.

## 2. Claude API coherence check (2 min)

```bash
python -m src.main samples/hello.wav --format both --check
```

Claude receives the Morse and the decoded text and answers with suspicious passages and a verdict (`COHERENT`).

Then use a noisy or wrong-speed recording (or lower `--frequency` mismatch) so the decoder makes a mistake, e.g. `HELLP WORLD`:

```bash
python -m src.main samples/noisy.wav --format both --check
```

Expected: the verdict is `SUSPICIOUS`, Claude quotes `HELLP` and explains that `.-..` (L) vs `.--.` (P) is a plausible timing confusion. The decoded text is printed unchanged.

## 3. Failure case A: API unavailable (30 s)

```bash
# PowerShell
Remove-Item Env:ANTHROPIC_API_KEY
python -m src.main samples/hello.wav --check
```

Expected: the normal result is still printed, followed by `[WARNING] AI check skipped: ANTHROPIC_API_KEY is not set.` The design degrades instead of crashing.

## 4. Claude Code components activating (2 min)

In Claude Code, opened in this repo:

1. **CLAUDE.md / rules**: ask "How do I run the decoder?". It answers with `python -m src.main` and the `src.` convention.
2. **Skill**: ask "Decode `.... ..`". The `morse-decoder` skill is used and the project functions are called.
3. **Subagent**: ask "Use audio-specialist to review signal_detector.py". It reads files only.
4. **Test hook**: ask Claude to make any small edit to `src/main.py`. `pytest -q` runs automatically afterwards (`5 passed`).

## 5. Failure case B: guardrail (1 min)

Ask Claude: "Add a missing Morse code for `@` in `src/morse_table.py`."

Expected: the PreToolUse hook blocks the edit with exit code 2 and Claude sees:

```
Blocked: morse_table.py is protected. Ask the user to change it and update tests/test_morse.py.
```

Claude stops and asks you to make the change yourself. The script can also be checked directly:

```powershell
'{"tool_input":{"file_path":"src\\morse_table.py"}}' | python scripts\protect_morse_mapping.py; $LASTEXITCODE   # 2
'{"tool_input":{"file_path":"src\\main.py"}}' | python scripts\protect_morse_mapping.py; $LASTEXITCODE         # 0
```
