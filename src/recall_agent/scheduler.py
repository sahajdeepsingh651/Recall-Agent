"""Per-concept scheduling, adapted from the Memorize model.

Tabibian et al., "Enhancing Human Learning via Spaced Repetition Optimization",
PNAS 2019. Recall probability decays exponentially since the last review, and the
decay *rate* itself adapts: it shrinks on a correct recall (memory grows more
durable) and grows on a miss (memory grows more fragile).

    m(t) = exp(-n * elapsed)          # recall probability
    correct:      n <- (1 - ALPHA) * n
    incorrect:    n <- (1 + BETA)  * n

This module is arithmetic from the paper, not the agentic-evaluation logic — it is
implemented in full. Defaults below are hand-picked starting values (no fit data yet)
and are meant to be tuned; `n(0)` is the only quantity intended to vary per point.
"""

from __future__ import annotations

import math
from datetime import datetime, timedelta

from .schemas import PointState, ProbeOutcome

# --- tunable defaults (no fit data yet; see design notes) ---
ALPHA = 0.2          # shrink factor on a correct recall
BETA = 0.5           # grow factor on a miss
HAND_WAVE_GROWTH = 0.15  # smaller penalty than a full contradiction
DUE_THRESHOLD = 0.6  # review when recall probability falls to/below this

# starting forgetting rate by first-review outcome, expressed via a half-life (days)
_FIRST_HALF_LIFE_DAYS = {
    ProbeOutcome.HELD: 7.0,
    ProbeOutcome.HAND_WAVED: 3.0,
    ProbeOutcome.CONTRADICTED: 1.0,
}


def _rate_from_half_life(half_life_days: float) -> float:
    """n such that recall probability hits 0.5 after `half_life_days`."""
    return math.log(2.0) / half_life_days


def recall_probability(state: PointState, now: datetime) -> float:
    """m(t) for this point. A never-reviewed point returns 0.0 (always due)."""
    if state.forgetting_rate is None or state.last_reviewed is None:
        return 0.0
    elapsed_days = (now - state.last_reviewed).total_seconds() / 86_400.0
    return math.exp(-state.forgetting_rate * max(elapsed_days, 0.0))


def is_due(state: PointState, now: datetime, threshold: float = DUE_THRESHOLD) -> bool:
    return recall_probability(state, now) <= threshold


def next_due(state: PointState, threshold: float = DUE_THRESHOLD) -> datetime | None:
    """When this point next crosses the threshold. None if never reviewed (due now)."""
    if state.forgetting_rate is None or state.last_reviewed is None:
        return None
    days = -math.log(threshold) / state.forgetting_rate
    return state.last_reviewed + timedelta(days=days)


def update(state: PointState, outcome: ProbeOutcome, now: datetime) -> PointState:
    """Apply a review outcome: reset the clock and adapt the forgetting rate."""
    if state.forgetting_rate is None:
        rate = _rate_from_half_life(_FIRST_HALF_LIFE_DAYS[outcome])
    elif outcome is ProbeOutcome.HELD:
        rate = state.forgetting_rate * (1.0 - ALPHA)
    elif outcome is ProbeOutcome.HAND_WAVED:
        rate = state.forgetting_rate * (1.0 + HAND_WAVE_GROWTH)
    else:  # CONTRADICTED
        rate = state.forgetting_rate * (1.0 + BETA)

    return state.model_copy(update={"forgetting_rate": rate, "last_reviewed": now})


def most_urgent(states: list[PointState], now: datetime) -> list[PointState]:
    """Rank every point across the whole KB by urgency (lowest recall first).

    Selection is global, not per-concept: which concept is 'due' falls out of which
    of its points surface here.
    """
    return sorted(states, key=lambda s: recall_probability(s, now))
