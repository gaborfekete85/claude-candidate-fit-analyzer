"""Tests for interview_brief.py."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

import interview_brief
from tests._fakes import FakeClient


def test_stream_brief_joins_chunks_and_focuses_on_top_tools() -> None:
    client = FakeClient(stream_chunks=["- Ask about ", "Kafka.\n", "- Probe Kubernetes depth."])
    profile = {"name": "Ada", "distributed_systems_tools": ["Kafka", "Kubernetes", "gRPC", "extra"]}

    brief = interview_brief.stream_brief(client, profile)

    assert brief == "- Ask about Kafka.\n- Probe Kubernetes depth."
    call = client.messages.calls[0]
    assert "Kafka, Kubernetes, gRPC" in call["messages"][0]["content"]


def test_run_writes_interview_brief(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    fake_client = FakeClient(stream_chunks=["- brief line"])
    monkeypatch.setattr(interview_brief, "get_client", lambda: fake_client)

    profile_path = tmp_path / "profile.json"
    profile_path.write_text(json.dumps({"name": "Ada", "distributed_systems_tools": []}), encoding="utf-8")
    out_dir = tmp_path / "results"

    brief = interview_brief.run(profile_path, out_dir)

    assert brief == "- brief line"
    assert (out_dir / "interview_brief.md").read_text() == "- brief line"
