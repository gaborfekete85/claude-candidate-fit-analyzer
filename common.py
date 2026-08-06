"""Shared helpers for the interview screening pipeline.

Model routing, Claude client construction, and JSON-block parsing used by
every pipeline stage (extract_screen, analyze_gaps, recommend,
interview_brief, calibrate). Keeping these in one place avoids the
copy-pasted fence-stripping logic scattered across the original notebook.
"""

from __future__ import annotations

import json
from typing import Any

import anthropic

HAIKU = "claude-haiku-4-5-20251001"
SONNET = "claude-sonnet-4-6"
OPUS = "claude-opus-4-6"

# USD per million tokens (in, out) — used to report pipeline cost.
PRICING: dict[str, dict[str, float]] = {
    HAIKU: {"in": 1.0, "out": 5.0},
    SONNET: {"in": 3.0, "out": 15.0},
    OPUS: {"in": 5.0, "out": 25.0},
}

_ROUTING = {"triage": HAIKU, "analysis": SONNET, "decision": OPUS}


def get_client() -> anthropic.Anthropic:
    """Build an Anthropic client, reading ANTHROPIC_API_KEY from the environment.

    Returns
    -------
    anthropic.Anthropic
        A ready-to-use client.
    """
    return anthropic.Anthropic()


def route(task_complexity: str) -> str:
    """Map a task's complexity to the appropriate model.

    Parameters
    ----------
    task_complexity : str
        One of 'triage', 'analysis', 'decision'.

    Returns
    -------
    str
        The model ID to use for that complexity tier.
    """
    return _ROUTING[task_complexity]


def parse_json_block(text: str) -> Any:
    """Parse a JSON value out of a Claude response, stripping any markdown fence.

    Handles bare JSON, ```json fenced blocks, and unlabeled ``` fenced blocks.

    Parameters
    ----------
    text : str
        Raw response text.

    Returns
    -------
    Any
        The parsed JSON value.
    """
    stripped = text.strip()
    if stripped.startswith("```"):
        lines = stripped.splitlines()
        lines = lines[1:]  # drop opening fence (```` ``` `` or ` ```json`)
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        stripped = "\n".join(lines)
    return json.loads(stripped)


def call_cost(input_tokens: int, output_tokens: int, model: str) -> float:
    """Compute the USD cost of one API call from token usage.

    Parameters
    ----------
    input_tokens : int
        Input tokens consumed.
    output_tokens : int
        Output tokens consumed.
    model : str
        Model ID used for the call (looked up in PRICING).

    Returns
    -------
    float
        Cost in USD.
    """
    pricing = PRICING[model]
    return (input_tokens * pricing["in"] + output_tokens * pricing["out"]) / 1_000_000
