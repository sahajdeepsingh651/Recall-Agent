"""Shared data models for Recall Agent.

These are the contracts passed between the agents and the scheduler. They are
deliberately the *stable* part of the system — the reasoning that produces and
consumes them lives in the agent modules and is intentionally unimplemented.
"""

from __future__ import annotations

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class ProbeOutcome(str, Enum):
    """Result of interrogating a single pressure point."""

    HELD = "held"                # answer engaged correctly; understanding survived
    HAND_WAVED = "hand_waved"    # vague / evasive; neither demonstrated nor refuted
    CONTRADICTED = "contradicted"  # answer conflicts with the source; a real miss


class PressurePoint(BaseModel):
    """One place a shallow answer on a concept tends to break.

    `citation` grounds the point in the knowledge base so evaluation checks against
    the source, not the model's priors.
    """

    id: str
    prompt: str = Field(..., description="What this point probes for.")
    citation: str = Field(..., description="Source span in the KB that grounds it.")


class ConceptMap(BaseModel):
    """The frozen, source-grounded map for a single concept.

    Authored once per concept and treated as immutable at review time. The finite
    `pressure_points` set is what bounds the interrogation (probes are selected from
    it, never invented), and `valid_alternatives` prevents penalizing correct-but-
    divergent answers.
    """

    concept_id: str
    title: str
    pressure_points: list[PressurePoint]
    valid_alternatives: list[str] = Field(default_factory=list)


class Question(BaseModel):
    """A fresh, application-level question targeting a subset of a concept's points."""

    concept_id: str
    text: str
    target_point_ids: list[str]


class ProbeResult(BaseModel):
    """The grader's verdict on one probe, plus the source it judged against."""

    point_id: str
    outcome: ProbeOutcome
    justification: str
    citation: str


class Evaluation(BaseModel):
    """Full result of interrogating one answer: the per-probe results and the
    depth-to-failure score derived from them."""

    concept_id: str
    results: list[ProbeResult]
    score: float = Field(..., ge=0.0, le=1.0,
                         description="Fraction of the concept's probed surface that held.")


class PointState(BaseModel):
    """Scheduling state for one pressure point (the schedulable granularity).

    `forgetting_rate` is the Memorize `n`; larger = decays faster. `last_reviewed`
    resets on every review. Absent history, `last_reviewed` is None and the point is
    always due.
    """

    point_id: str
    forgetting_rate: float | None = None
    last_reviewed: datetime | None = None
