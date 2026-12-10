# Final Project — Intelligent Programmer Support Systems

## 1. Project Requirements

### 1.1 Pick a target codebase
Either:
- An existing open-source repository (recommended — more realistic constraints), or
- A small-to-medium codebase you scaffold yourself (minimum: multiple modules, an existing test suite or one you add).

State your choice and why in your proposal (Section 5).

### 1.2 Pick a concrete problem your system solves
Your system must address a specific, named pain point for developers working in that codebase — not "help with coding" in general. Examples (pick one, adapt one, or propose your own, subject to instructor approval):
- Automated, security-aware code review for every pull request.
- Onboarding assistant that answers new-contributor questions grounded only in the actual repo (RAG-style), refusing to guess.
- Release-readiness assistant that checks changelog, test status, and migration safety before a release.
- Bug-triage assistant that classifies, deduplicates, and drafts fix suggestions for incoming issues.
- Documentation-drift detector that flags when code changes make existing docs inaccurate.

### 1.3 Required technical components
Your system must include **all** of the following:

| # | Requirement | Where it was taught |
|---|---|---|
| 1 | At least one component built directly on the Claude API (Python), not just Claude Code interactively — e.g. a script, a CI step, a small service | Labs 1–4 |
| 2 | A project `CLAUDE.md` that encodes real conventions for your target codebase | Lab 6 |
| 3 | At least **three** of: a custom skill, a custom subagent, a hook, a custom output style, an MCP integration | Labs 7–11 |
| 4 | Evidence of deliberate context/session management (not just default behavior) | Lab 6 |
| 5 | At least one guardrail — something your system actively prevents, not just assists with | Lab 10 (or equivalent) |

You may reuse and extend artifacts from Labs 1–12, but they must be adapted to your chosen codebase and problem, not submitted unchanged.

### 1.4 Out of scope
- Building a new foundation model, fine-tuning, or anything requiring GPU training — this course is about *using* Claude and Claude Code, not training models.
- Pure UI/frontend work with no agentic or API substance.

## 2. Deliverables

Submit a single repository (or archive) containing:

1. **`README.md`** — problem statement, who it's for, how to run/demo it, architecture diagram or description.
2. **The working system** — all code, configuration (`CLAUDE.md`, `.claude/` contents, hook scripts, skill/agent definitions, output style), and any Claude API code.
3. **`DESIGN.md`** — a written design document (800–1500 words) covering:
   - Why you scoped the problem the way you did.
   - Which pieces run on the raw Claude API vs. Claude Code, and why.
   - At least one tradeoff you made and what you gave up.
   - At least one thing that didn't work on your first attempt, and what you changed.
4. **`DEMO.md` or a short recording** (5–8 minutes) — a walkthrough of the system solving the real problem end to end, including one failure case and how your guardrail or design handles it.
5. **`REFLECTION.md`** (300–600 words) — in light of the whole course, what would you build differently if this were a production system supporting a 50-engineer team instead of a course project?


## 3. Grading Rubric (100 points)

| Category | Points | What's assessed |
|---|---|---|
| Problem framing & scope | 10 | Is the problem specific, real, and appropriately scoped (not trivial, not unachievable)? |
| Claude API usage | 15 | Correct, idiomatic use of the Messages API where it's the right tool; sound error handling |
| Claude Code integration depth | 25 | Correct, non-superficial use of the required `CLAUDE.md` + 3 components; components actually activate during the demo, not just exist as files |
| Guardrail / safety design | 10 | A real guardrail that is demonstrated catching a real failure case |
| Working demo | 15 | The system runs and solves the stated problem end to end on the chosen codebase |
| Design documentation | 15 | `DESIGN.md` clearly explains *why*, not just *what*; tradeoffs are specific and grounded in what was actually built |
| Reflection | 10 | Reflection is specific to this project's experience, not generic |


## 4. Submission Instructions

- Submit a link to a git repository (preferred) or a `.zip` archive containing the full repo history if git access isn't available.
- Do not include real API keys, customer data, or credentials anywhere in the submission — use placeholders and document required environment variables in `README.md`.
- If your target codebase is a third-party open-source project, submit your additions as a fork or a patch/diff, not a full copy of someone else's repository, unless its license and size make that impractical (check with your instructor).