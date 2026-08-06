"""Streaming interviewer brief generator (Sonnet).

Self-contained script — Subagent 2 of the recommend-and-calibrate skill:
- Reads screening/profile.json.
- Streams a 3-bullet interviewer brief from Sonnet.
- Writes results/interview_brief.md.
"""

from __future__ import annotations

import json
from pathlib import Path

import anthropic

from common import SONNET, get_client

BASE_DIR = Path(__file__).resolve().parent
PROFILE_PATH = BASE_DIR / "screening" / "profile.json"
RESULTS_DIR = BASE_DIR / "results"

BRIEF_SYSTEM_PROMPT = "You are a technical interview coach. 3 bullet points."


def stream_brief(client: anthropic.Anthropic, profile: dict) -> str:
    """Stream an interviewer brief for the given candidate profile.

    Parameters
    ----------
    client : anthropic.Anthropic
        API client.
    profile : dict
        Extracted candidate profile.

    Returns
    -------
    str
        The full brief, assembled from streamed chunks.
    """
    top_tools = ", ".join(profile.get("distributed_systems_tools", [])[:3])
    chunks: list[str] = []
    with client.messages.stream(
        model=SONNET,
        max_tokens=256,
        system=BRIEF_SYSTEM_PROMPT,
        messages=[{
            "role": "user",
            "content": (
                f"Write an interviewer brief for {profile.get('name', 'the candidate')}.\n"
                f"Focus on: {top_tools}"
            ),
        }],
    ) as stream:
        for chunk in stream.text_stream:
            chunks.append(chunk)
    return "".join(chunks)


def run(profile_path: Path, out_dir: Path) -> str:
    """Execute the interview brief stage end-to-end and persist the result.

    Parameters
    ----------
    profile_path : Path
        Path to profile.json produced by extract_screen.py.
    out_dir : Path
        Directory to write interview_brief.md into.

    Returns
    -------
    str
        The generated brief text.
    """
    profile = json.loads(profile_path.read_text(encoding="utf-8"))
    client = get_client()

    candidate_name = profile.get("name", "candidate")
    print(f"[interview_brief] Streaming interviewer brief for {candidate_name} (Sonnet)...")
    brief = stream_brief(client, profile)

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "interview_brief.md").write_text(brief, encoding="utf-8")
    print(f"[interview_brief] Saved interview_brief.md ({len(brief)} chars) to {out_dir}")

    return brief


def main() -> None:
    """Run the interview brief stage against the project's default paths."""
    run(PROFILE_PATH, RESULTS_DIR)


if __name__ == "__main__":
    main()
