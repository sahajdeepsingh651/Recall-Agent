# recall_agent

An AI spaced-repetition system that tests **understanding, not recall** over Sahaj's personal knowledge base. It generates transfer/application questions, evaluates answers by **bounded Socratic interrogation against a grounded pressure-point map**, and reschedules concepts by **depth-to-failure** — not by ideal-answer comparison.

## Source of truth

Design and rationale live in the vault, not here:
`~/obsidian_vault/projects/recall_agent/` — read `SCHEMA.md` first, then:
- `wiki/decisions/evaluation-protocol.md` — the protocol + a resistance log of 7 approaches ruled out (embedding similarity, ideal-answer comparison, rubric-as-checklist, free-form interrogation, single adversarial judge, judge-tower, item-level SM-2/FSRS) and why each failed.
- `wiki/architecture/architecture-diagram.md` — 3 diagrams: full system, the bounded-interrogation loop (why it always terminates), isolation/grounding boundaries.

This repo (`~/Projects/recall_agent/`) is where the *code* will live once the stack is confirmed. It is a separate git repo from the vault by design — matches the existing convention (e.g. `jscraper`, `alarmy` also have this vault-wiki / code-repo split).

## Status (2026-07-23)

Design phase, no code yet. The evaluation protocol is settled, and the scheduling question (A vs B) is now resolved: **B** — a fresh question is generated each revisit; the concept it's built on is the stable, schedulable unit ("question wont be same, the concepts on which they are build they will be same" — Sahaj). Concept-level mastery tracking follows from this, not item-level SM-2/FSRS.

Still open, neither blocks continuing design: grading robustness (single grader vs. two-sided prosecutor+defender) and the implementation stack. The actual concept-mastery scoring model (how a depth-to-failure score updates a concept's next interval) is newly unlocked but not yet designed.

## Intended stack (unconfirmed — confirm before scaffolding)

Python — **LangGraph** for the interrogation loop (the bounded probe/terminate cycle maps directly to a graph with conditional edges), **LangChain** for structured I/O (question schema, grading schema), **MCP** for KB access (read notes/sources, and later expose the same tool surface other agents could use). Model: vendor API (offline/local was considered and ruled out).

## Working style

Sahaj is in **learning mode** for this project — full methodology, hypothesis-first, decisions surfaced not made for him. See `~/.claude/CLAUDE.md` for the general house rules (modes, Forge loop, wiki update discipline). When implementation starts: he owns architecture/tradeoff decisions; ask before making large or hard-to-reverse calls (schema, framework choices, public interfaces).
