"""Interrogator / grader: bounded Socratic probing of an answer.

Probes only points drawn from the frozen ConceptMap (which is what makes the loop
terminate), judges each against its source citation, and scores by depth-to-failure.
Stops on first failure, on budget exhaustion, or when the map is covered.

INTENTIONALLY UNIMPLEMENTED — this is core learning-project surface.
"""

from __future__ import annotations

from ..schemas import ConceptMap, Evaluation, Question


def interrogate(question: Question, answer: str, concept_map: ConceptMap,
                max_probes: int = 3) -> Evaluation:
    """Probe a free-form answer and return a depth-to-failure Evaluation."""
    raise NotImplementedError("Bounded interrogation — build in learning mode.")
