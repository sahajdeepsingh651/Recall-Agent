"""LangGraph wiring of the review loop.

The review is a state machine: select a due point → generate a question → collect the
answer → interrogate (a bounded loop with conditional edges) → score → update the
schedule. The conditional "probe again vs. stop" edge is what this graph exists to
express.

Scaffold: the intended node/edge topology is documented; assembly is unimplemented.
"""

from __future__ import annotations

# from langgraph.graph import StateGraph, END


def build_review_graph():
    """Assemble the review-loop graph.

    Nodes:  select_due -> generate_question -> collect_answer -> interrogate -> schedule
    Edge:   interrogate --(held & budget left)--> interrogate   (probe another point)
            interrogate --(failed | budget spent | map covered)--> schedule
    """
    raise NotImplementedError("Review-loop graph — build in learning mode.")
