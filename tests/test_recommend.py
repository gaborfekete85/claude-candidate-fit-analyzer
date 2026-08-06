"""Tests for recommend.py."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

import recommend
from tests._fakes import FakeBlock, FakeClient, FakeResponse


def test_recommend_extracts_recommendation_and_thinking_length() -> None:
    rec = {"recommendation": "hire", "confidence": 0.8}
    client = FakeClient(responses=[FakeResponse([
        FakeBlock("thinking", thinking="considering the evidence..."),
        FakeBlock("text", text=json.dumps(rec)),
    ])])

    result, thinking_chars, usage = recommend.recommend(client, "jd", {"name": "Ada"}, "gap text")

    assert result == rec
    assert thinking_chars == len("considering the evidence...")
    assert usage.input_tokens == 10


def test_recommend_sets_thinking_budget_and_omits_temperature() -> None:
    rec = {"recommendation": "hire"}
    client = FakeClient(responses=[FakeResponse([FakeBlock("text", text=json.dumps(rec))])])

    recommend.recommend(client, "jd", {"name": "Ada"}, "gap text", thinking_budget=1234)

    call = client.messages.calls[0]
    assert call["thinking"] == {"type": "enabled", "budget_tokens": 1234}
    assert "temperature" not in call


def test_run_writes_recommendation_json(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    rec = {"recommendation": "hire", "confidence": 0.8}
    fake_client = FakeClient(responses=[FakeResponse([FakeBlock("text", text=json.dumps(rec))])])
    monkeypatch.setattr(recommend, "get_client", lambda: fake_client)

    jd_path = tmp_path / "jd.txt"
    jd_path.write_text("Senior Engineer role", encoding="utf-8")
    profile_path = tmp_path / "profile.json"
    profile_path.write_text(json.dumps({"name": "Ada"}), encoding="utf-8")
    gaps_path = tmp_path / "gap_analysis.json"
    gaps_path.write_text(json.dumps({"turn1": "gap text", "turn2": "no"}), encoding="utf-8")
    out_dir = tmp_path / "results"

    result = recommend.run(jd_path, profile_path, gaps_path, out_dir)

    saved = json.loads((out_dir / "recommendation.json").read_text())
    assert saved["recommendation"] == rec
    assert result["recommendation"] == rec
