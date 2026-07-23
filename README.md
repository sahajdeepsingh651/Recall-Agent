# Recall Agent

An AI spaced-repetition system that tests **understanding, not recall**.

Recall Agent reads your own notes, generates *application-level* questions about the
concepts in them, evaluates your free-form answers through adaptive Socratic follow-ups,
and reschedules each concept based on how deeply your understanding held up — resurfacing
material just before you're likely to forget it.

It is **not** a flashcard app. It does not check whether you can recite a definition; it
probes whether you can apply, defend, and extend a concept in situations the source never
spelled out.

## Why

Classic spaced-repetition (Anki, SM-2) optimizes *recall* of atomic facts. That's the wrong
target for conceptual material: re-asking a fixed question just trains you to remember your
last answer. Recall Agent instead treats the **concept** as the schedulable unit, generates a
*fresh* question each time, and grades by **depth-to-failure** against a grounded map of where
a shallow answer on that concept tends to break.

## Architecture

```
Knowledge base
      │
      ▼
Concept-map generator ──► (finite, source-grounded "pressure-point" map per concept)
      │
      ▼
Question generator ──► fresh application-level question   ┐  isolated contexts:
      │                                                   │  the grader never sees
      ▼                                                   │  the generator's reasoning
Interrogator / grader ──► bounded probing against the map ┘
      │
      ▼
Scheduler ──► per-concept forgetting rate → next review
```

- **Concept-map generator** — derives, from the knowledge base, the finite set of "pressure
  points" where a shallow answer on a concept cracks. Authored once per concept, adversarially
  critiqued, then frozen.
- **Question generator** — given a concept + target pressure points, writes a fresh question.
  Runs in a *separate context* from the map author (generator–verifier separation) so it can't
  inherit the author's blind spots.
- **Interrogator / grader** — probes the answer only against points drawn from the frozen map
  (which is what guarantees the interrogation terminates), grounded in the source, and scores
  by depth-to-failure.
- **Scheduler** — adapts the *Memorize* model (Tabibian et al., PNAS 2019): each concept carries
  a forgetting rate that decays on success and rises on failure; a concept is "due" when its
  recall probability crosses a threshold.

Tooling: **LangGraph** for the interrogation loop (a state machine with conditional edges),
**LangChain** for structured question/grading I/O, **MCP** for exposing the knowledge base to
the agents as tools.

## Status

**Early development.** The design is settled (see design notes below). In this repo:

- ✅ `scheduler.py` — the forgetting-rate / due-time math is implemented and tested by hand.
- 🚧 `agents/`, `graph.py`, `mcp_server.py` — scaffolded with typed interfaces; the reasoning
  logic is intentionally left unimplemented (this is a learning project — the agentic
  evaluation is being built by hand, deliberately).

Design rationale, the full evaluation protocol, and the resistance log of ruled-out approaches
live in a separate design vault, not in this repo.

## Layout

```
src/recall_agent/
  schemas.py          # shared data models (Pydantic)
  scheduler.py        # Memorize-based per-concept scheduling (implemented)
  mcp_server.py       # exposes the knowledge base as MCP tools (scaffold)
  graph.py            # LangGraph wiring of the review loop (scaffold)
  agents/
    concept_map.py    # concept → pressure-point map (scaffold)
    question_generator.py
    interrogator.py
  cli.py              # entry point (scaffold)
```

## Reference

- B. Tabibian, U. Upadhyay, A. De, A. Zarezade, B. Schölkopf, M. Gomez-Rodriguez.
  *Enhancing Human Learning via Spaced Repetition Optimization.* PNAS, 2019.
