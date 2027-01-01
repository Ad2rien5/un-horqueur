# REFLECTION

This project was small: five modules, one API call, a handful of Claude Code files. Supporting 50 engineers would change most of my decisions, because the hard problems stop being technical and become problems of coordination, cost and trust.

**Evaluation, not anecdotes.** I validated the AI check by reading a few outputs. With 50 engineers I would build a labelled set of audio files with known transcripts, including noisy ones, and measure how often the check flags real errors and how often it cries wolf. A reviewer that is wrong often enough teaches people to ignore it. Every prompt or model change would run against this set in CI, since model output is non-deterministic and unit tests with a fake client, as I wrote, only prove the plumbing.

**Cost, latency and reliability.** My call is synchronous with one retry-free request and a 30 s timeout. In production I would add retries with backoff, rate-limit handling, caching by input hash, a cheaper model for the first pass, and a monthly budget per team with logging of tokens. The AI step would run in CI or a service rather than on every developer's machine with a personal key, and keys would live in a secret manager.

**Guardrails that cannot be bypassed.** My protection hook matches a file name in Claude Code only. A shell command or another editor bypasses it. For a team I would enforce the same rule server-side, with CODEOWNERS plus a required review and a CI check that fails if the Morse table changes without matching tests. Hooks would remain a fast first line of feedback, not the control itself.

**Shared configuration as a product.** CLAUDE.md, skills and rules would be versioned, reviewed in pull requests and owned by someone, because stale instructions are worse than none. I would move team-wide settings to managed settings, keep personal ones local, and trim CLAUDE.md regularly; my path-scoped rules were a good start for keeping context small, but I did not measure their effect on cost or quality.

**Test hook at scale.** Running the whole suite after every edit works for five tests. With a real suite it would freeze the agent, so I would run only affected tests in the hook and the full suite in CI.

**Security and privacy.** Audio transcripts may be confidential. I would define what may be sent to an external API, redact where needed and document retention, which I did not address at all here.

**What I would keep.** The decision that Claude reports and never rewrites. It keeps the deterministic decoder as the source of truth and made every failure visible. The simple error type that degrades gracefully also transfers directly.

Finally, I underestimated how much of the value came from small, boring repairs such as making the code run consistently from one entry point. In production I would invest in that foundation (tests, CI, one command to run) before adding any more AI.
