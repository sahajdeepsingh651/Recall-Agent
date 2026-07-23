"""MCP server exposing the knowledge base as tools for the agents.

Gives the agents read access to notes/sources so every generated question and every
grade can be grounded in — and cite — the actual source material rather than the
model's parametric priors.

Scaffold: tool surface is sketched; retrieval is intentionally unimplemented.
"""

from __future__ import annotations

# from mcp.server.fastmcp import FastMCP
# server = FastMCP("recall-agent-kb")


def search_notes(query: str, k: int = 5) -> list[dict]:
    """Return the top-k knowledge-base chunks relevant to `query`.

    Each chunk carries an id/citation so downstream grading can reference the source.
    """
    raise NotImplementedError("KB retrieval tool — build in learning mode.")


def get_note(note_id: str) -> str:
    """Return the full text of a note by id."""
    raise NotImplementedError("KB fetch tool — build in learning mode.")
