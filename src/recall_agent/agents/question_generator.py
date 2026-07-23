"""Question generator: concept + target pressure points → a fresh question.

Sees only the concept and the points to target — never the concept-map author's
reasoning (generator–verifier separation). Emits a typed Question via LangChain
structured output.

INTENTIONALLY UNIMPLEMENTED — this is core learning-project surface.
"""

from __future__ import annotations

from ..schemas import ConceptMap, Question


def generate_question(concept_map: ConceptMap, target_point_ids: list[str]) -> Question:
    """Write a fresh, application-level question targeting the given points."""
    raise NotImplementedError("Question generation — build in learning mode.")
