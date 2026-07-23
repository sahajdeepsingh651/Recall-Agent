"""Concept-map generator: concept + KB → frozen pressure-point map.

Derives the finite set of places a shallow answer on a concept cracks, grounds each
in a source citation, and (separately) adversarially critiques the map before it is
frozen. Runs in its own context, isolated from the question generator.

INTENTIONALLY UNIMPLEMENTED — this is core learning-project surface.
"""

from __future__ import annotations

from ..schemas import ConceptMap


def build_concept_map(concept_id: str, kb_query) -> ConceptMap:
    """Author a frozen pressure-point map for one concept.

    Args:
        concept_id: the concept to map.
        kb_query: callable exposing the knowledge base (see mcp_server).

    Returns:
        A frozen ConceptMap with source-grounded pressure points.
    """
    raise NotImplementedError("Concept-map generation — build in learning mode.")
