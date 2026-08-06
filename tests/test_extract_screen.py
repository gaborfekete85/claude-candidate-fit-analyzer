"""Tests for extract_screen.py."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

import extract_screen
from tests._fakes import FakeBlock, FakeClient, FakeResponse


def test_extract_profile_parses_json_response() -> None:
    profile = {"name": "Ada", "seniority_level": "staff"}
    client = FakeClient(responses=[FakeResponse([FakeBlock("text", text=json.dumps(profile))])])

    result = extract_screen.extract_profile(client, "cv text")

    assert result == profile
    assert client.messages.calls[0]["model"] == extract_screen.HAIKU


def test_triage_returns_pass() -> None:
    client = FakeClient(responses=[FakeResponse([FakeBlock("text", text="pass")])])

    assert extract_screen.triage(client, {"name": "Ada"}, "10+ years") == "pass"


def test_triage_returns_fail() -> None:
    client = FakeClient(responses=[FakeResponse([FakeBlock("text", text="fail")])])

    assert extract_screen.triage(client, {"name": "Ada"}, "10+ years") == "fail"


def test_triage_rejects_unexpected_output() -> None:
    client = FakeClient(responses=[FakeResponse([FakeBlock("text", text="maybe")])])

    with pytest.raises(ValueError):
        extract_screen.triage(client, {"name": "Ada"}, "10+ years")


def test_run_writes_profile_and_triage(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    profile = {"name": "Ada", "seniority_level": "staff"}
    fake_client = FakeClient(responses=[
        FakeResponse([FakeBlock("text", text=json.dumps(profile))]),
        FakeResponse([FakeBlock("text", text="pass")]),
    ])
    monkeypatch.setattr(extract_screen, "get_client", lambda: fake_client)

    cv_path = tmp_path / "cv.md"
    cv_path.write_text("Ada Lovelace, 15 years of software engineering.", encoding="utf-8")
    out_dir = tmp_path / "screening"

    result = extract_screen.run(cv_path, out_dir)

    assert result == {"profile": profile, "triage": "pass"}
    assert json.loads((out_dir / "profile.json").read_text()) == profile
    assert json.loads((out_dir / "triage.json").read_text())["result"] == "pass"
