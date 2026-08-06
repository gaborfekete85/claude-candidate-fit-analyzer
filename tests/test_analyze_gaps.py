"""Tests for analyze_gaps.py."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

import analyze_gaps
from tests._fakes import FakeBlock, FakeClient, FakeResponse


def test_run_gap_analysis_carries_history_across_turns() -> None:
    client = FakeClient(responses=[
        FakeResponse([FakeBlock("text", text="Gap 1, Gap 2, Gap 3")]),
        FakeResponse([FakeBlock("text", text="No, does not disqualify.")]),
    ])

    turn1, turn2, history = analyze_gaps.run_gap_analysis(client, "jd text", "cv text")

    assert turn1 == "Gap 1, Gap 2, Gap 3"
    assert turn2 == "No, does not disqualify."
    assert len(history) == 4  # user, assistant, user, assistant
    second_call = client.messages.calls[1]
    assert len(second_call["messages"]) == 3  # Claude sees turn 1's answer


def test_run_writes_gap_analysis_files(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    fake_client = FakeClient(responses=[
        FakeResponse([FakeBlock("text", text="Gap 1, Gap 2, Gap 3")]),
        FakeResponse([FakeBlock("text", text="No.")]),
    ])
    monkeypatch.setattr(analyze_gaps, "get_client", lambda: fake_client)

    jd_path = tmp_path / "jd.txt"
    jd_path.write_text("Senior Engineer role", encoding="utf-8")
    cv_path = tmp_path / "cv.md"
    cv_path.write_text("Ada Lovelace CV", encoding="utf-8")
    profile_path = tmp_path / "profile.json"
    profile_path.write_text(json.dumps({"name": "Ada"}), encoding="utf-8")
    out_dir = tmp_path / "screening"

    result = analyze_gaps.run(jd_path, cv_path, profile_path, out_dir)

    assert result == {"turn1": "Gap 1, Gap 2, Gap 3", "turn2": "No."}
    assert "Ada" in (out_dir / "gap_analysis.md").read_text()
    saved = json.loads((out_dir / "gap_analysis.json").read_text())
    assert saved["turn2"] == "No."
    assert len(saved["history"]) == 4
