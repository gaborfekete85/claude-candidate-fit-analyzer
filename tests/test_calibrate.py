"""Tests for calibrate.py."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

import calibrate
from tests._fakes import FakeBlock, FakeClient, FakeResponse


def test_calibrate_parses_calibration_response() -> None:
    cal = {"calibration": "confirm", "final_recommendation": "hire"}
    client = FakeClient(responses=[FakeResponse([FakeBlock("text", text=json.dumps(cal))])])

    result = calibrate.calibrate(client, {"recommendation": "hire"}, "cv text")

    assert result == cal
    call = client.messages.calls[0]
    assert call["thinking"] == {"type": "adaptive"}


def test_calibrate_raises_when_no_text_block() -> None:
    client = FakeClient(responses=[FakeResponse([FakeBlock("thinking", thinking="...")])])

    with pytest.raises(ValueError):
        calibrate.calibrate(client, {"recommendation": "hire"}, "cv text")


def test_run_writes_calibration_json(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    cal = {"calibration": "confirm", "final_recommendation": "hire"}
    fake_client = FakeClient(responses=[FakeResponse([FakeBlock("text", text=json.dumps(cal))])])
    monkeypatch.setattr(calibrate, "get_client", lambda: fake_client)

    rec_path = tmp_path / "recommendation.json"
    rec_path.write_text(json.dumps({"recommendation": {"recommendation": "hire"}}), encoding="utf-8")
    cv_path = tmp_path / "cv.md"
    cv_path.write_text("Ada Lovelace CV", encoding="utf-8")
    out_dir = tmp_path / "results"

    result = calibrate.run(rec_path, cv_path, out_dir)

    assert result == cal
    assert json.loads((out_dir / "calibration.json").read_text()) == cal
