"""Tests for common.py."""

from __future__ import annotations

import pytest

import common


def test_route_maps_task_complexity_to_model() -> None:
    assert common.route("triage") == common.HAIKU
    assert common.route("analysis") == common.SONNET
    assert common.route("decision") == common.OPUS


def test_parse_json_block_handles_bare_json() -> None:
    assert common.parse_json_block('{"a": 1}') == {"a": 1}


def test_parse_json_block_strips_json_fenced_block() -> None:
    text = '```json\n{"a": 1}\n```'
    assert common.parse_json_block(text) == {"a": 1}


def test_parse_json_block_strips_bare_fenced_block() -> None:
    text = '```\n{"a": 1}\n```'
    assert common.parse_json_block(text) == {"a": 1}


def test_call_cost_uses_model_pricing() -> None:
    cost = common.call_cost(1_000_000, 1_000_000, common.HAIKU)
    assert cost == pytest.approx(1.0 + 5.0)
