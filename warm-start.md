## judge_evaluation — 2026-07-23
<!-- via /warm-start · 2026-07-23 18:21 · author: claude-sonnet-5 -->

### ▶ Next step
- A vs B is now **decided: B** — fresh question per revisit, concept is the stable schedulable unit. Pick next between: grading robustness (single grader vs. two-sided prosecutor+defender) and confirming the stack — or start designing the concept-mastery scoring model this decision just unlocked (how a depth-to-failure score updates a concept's next interval; not yet designed).

### ◌ Open loops
- Grading robustness: single grader vs. two-sided prosecutor+defender against the fixed map — deferred, add only if the single grader proves unreliable in practice.
- Stack unconfirmed: Python/LangGraph/LangChain/MCP is intended, nothing scaffolded yet.
- Concept-mastery scoring model (the interval-update math) — newly unlocked by the A/B resolution, not yet designed.
- The crux/verdict blockquote in `discourse/when-agents-earn-their-place/when-agents-earn-their-place.md` (vault) is still a placeholder — his to write.
- Session-transfer mechanics: confirmed Claude Code buckets session transcripts by directory-encoded path under `~/.claude/projects/` (no separate index db) — `/home/sahaj/Projects/recall_agent` encodes as `-home-sahaj-Projects-recall-agent` (underscores become hyphens too, confirmed empirically). Copying this session's `.jsonl` into that bucket dir should make it resumable from here, but untested/unexecuted — a copy would only be current as of whenever it's made.

### ✗ Ruled out
- Full evaluation-design resistance log (similarity/embedding scoring, ideal-answer comparison, rubric-as-checklist, free-form adversarial interrogation, single adversarial judge, judge-tower, item-level SM-2/FSRS) → `wiki/decisions/evaluation-protocol.md` in the vault. Don't re-litigate without a new argument.
- Which-project-to-build resistance log (email triage, syntax lookup, KB clustering, A2A, offline/local model, and 3 more) → `discourse/when-agents-earn-their-place/` in the vault.
- Scheduling **A** (re-ask the identical question each revisit) — decays to recall after ~2 reps once you remember your own last answer. → `discourse/recall-mechanism/` in the vault.

### ↪ Where things stand
- Evaluation protocol settled; scheduling resolved to **B** (fresh question, same concept). Promoted from discourse to Project — vault wiki at `~/obsidian_vault/projects/recall_agent/` (SCHEMA, decisions, 3 architecture diagrams filed), two discourse threads filed (`when-agents-earn-their-place/`, `recall-mechanism/`), code repo here (`~/Projects/recall_agent`) git-initialized with a bridging `CLAUDE.md`. No code written yet.

---
