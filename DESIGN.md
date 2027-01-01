# DESIGN

## 1. Scope

**Codebase.** Morse Detector is a small Python CLI (about 300 lines) that turns an audio recording into Morse notation and readable text. It has several modules (loader, signal detector, decoder, table, config) and, before this project, no tests. I chose it because it is small enough to understand fully, but has a real weakness: it is "a functional starting implementation, not yet a robust decoder for noisy recordings" (`subject/info.md`).

**Pain point.** The decoder gives an answer even when timing detection is wrong. A shifted threshold turns `E` into `I`, or a word gap into a letter gap, and the output still looks plausible. The only signal of failure is a `?` for unknown sequences. A developer tuning `config.py` has no quick way to know whether the text is right.

**Scope decision.** I deliberately did *not* rewrite the signal processing, which would be a DSP project, and not what this course is about. Instead the existing decoder stays almost untouched and I added:

1. a Claude API check (`src/ai_checker.py`, `--check` flag) that reviews the decoded text and reports suspicious passages;
2. a Claude Code setup (CLAUDE.md, skill, subagent, rules, two hooks) that keeps future development on this codebase safe and tested.

The check is a *reviewer*, never a corrector: it cannot change the output. This keeps the scope small, and keeps the deterministic decoder the single source of truth.

## 2. Raw Claude API vs. Claude Code

| Piece | Runs on | Why |
|---|---|---|
| Coherence check of decoded text | **Raw Claude API** (`anthropic` SDK, Messages API) | It is a runtime feature of the product. End users run `--check` with no Claude Code installed; it must be scriptable, testable, with explicit timeout, model and error handling. |
| `CLAUDE.md`, rules, skill, subagent | **Claude Code** | They shape how an engineer's agent behaves while *developing* the repo; they are not part of the shipped CLI. |
| Protection hook (PreToolUse) and test hook (PostToolUse) | **Claude Code** | Hooks intercept Claude Code's tool calls; the raw API has no equivalent. |

The rule I applied: if the behaviour is needed when the program runs, it is API code; if it governs how an agent edits the program, it is Claude Code configuration.

**API details.** `analyze_morse(morse, text, client=None)` sends both the raw Morse and the decoded text, so Claude can reason about plausible confusions (E/I/S, T/M/O) rather than only spell-checking. A system prompt states that `?` marks unknown sequences and forbids silent rewriting. The function raises a single `AICheckError` for a missing key, empty text, API error or empty response; `main.py` catches it and prints a warning, so a network failure never loses the local decoding result. The client accepts injection, so tests use a fake and never hit the network.

**Claude Code pieces.**
- `CLAUDE.md` records the real layout, the `src.` import convention, the test command and the hard rules.
- `.claude/rules/` holds three path-scoped files (audio, Morse encoding, testing) so that audio rules only load when audio files are touched. This is the deliberate context management: the always-loaded `CLAUDE.md` stays short and details load on demand.
- `morse-decoder` skill tells the agent to use the existing pipeline and never to guess an unknown sequence.
- `audio-specialist` subagent is read-only (`Read, Grep, Glob`), so it can review the fragile audio code in its own context without being able to break anything.
- PostToolUse hook runs `python -m pytest -q` after every edit.
- PreToolUse hook (`scripts/protect_morse_mapping.py`) is the guardrail: it blocks any Write/Edit on `morse_table.py` with exit code 2.

## 3. Tradeoffs

**Tradeoff 1: reviewer, not corrector.** A tempting design lets Claude fix the text. It would often produce a nicer result, since a language model easily turns `HELLP WORLD` into `HELLO WORLD`. But then the output would no longer be a measurement of the audio: a model can "repair" a message into something the sender never sent, and the user cannot tell. I gave up automatic correction and accepted that the user must read a report. Decoded output is unchanged and auditable.

**Tradeoff 2: a hard block on the table instead of a soft rule.** The Morse table is the ground truth, and an agent "fixing" a failing test by editing the table is a realistic failure. A guideline in `CLAUDE.md` can be ignored; a hook cannot. The cost is that legitimate changes to the table now need a human (or removing the hook), and the hook matches on file name only, so it does not stop a shell command such as `sed` from editing the file. I accepted this as a guardrail against accidents, not against a determined user.

**Tradeoff 3: running the full test suite after every edit.** It is cheap now (5 tests, about 3 s). It would not scale to a large suite; see REFLECTION.md.

## 4. What did not work at first

**The repo itself did not run as a package.** My first plan was to add `ai_checker.py` next to the others and import it like `main.py` did (`from config import ...`). While checking that the tests could import the decoder, I found that `morse_decoder.py` imports `from src.morse_table import ...` (changed in the last commit that split out the table) while `main.py` used flat imports. Running from `src/` failed on one and running from the root failed on the other, so no single command worked. I changed `main.py` to use `src.` imports and documented `python -m src.main` as the entry point in README and CLAUDE.md. This is a small change directly tied to my work, because tests and the hooks need one consistent way to run the code.

**The guardrail hook as first written would not have informed Claude.** The draft script printed its message to stdout. For a PreToolUse hook, exit code 2 blocks the call and the message fed back to Claude comes from *stderr*; on stdout it is invisible to the agent, which would be blocked without knowing why. I moved the message to stderr and made it actionable ("ask the user to change it and update tests"). I also normalised Windows backslashes in the path, since the development machine is Windows and `endswith("morse_table.py")` on its own would work, but a path-prefixed check would not.

**The suggested prompt was too vague.** The initial prompt asked "identify potential errors" of the text alone. Without the raw Morse and the explanation of `?`, Claude can only guess about spelling. Adding the Morse notation, the system prompt and a fixed verdict line (`COHERENT` or `SUSPICIOUS`) made the answer structured and comparable between runs.

## 5. Limits

The check cannot detect errors in a message that is valid but wrong (for example random letters that form a real word), it needs network access and a paid key, and its output is non-deterministic. Only the deterministic parts (decoder, guardrail script, error handling with a fake client) are covered by tests; the live Claude answer is verified manually in DEMO.md.
