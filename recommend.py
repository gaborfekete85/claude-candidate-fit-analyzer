"""Extended-thinking hiring recommendation (Sonnet).

Self-contained script — Subagent 1 of the recommend-and-calibrate skill:
- Reads job_description.txt, screening/profile.json, screening/gap_analysis.json.
- Calls Sonnet with thinking enabled (budget_tokens=5000) to produce a
  structured hiring recommendation.
- Writes results/recommendation.json for the calibrate stage to consume.
"""

from __future__ import annotations

import json
from pathlib import Path

import anthropic

from common import SONNET, get_client, parse_json_block

BASE_DIR = Path(__file__).resolve().parent
JOB_DESCRIPTION_PATH = BASE_DIR / "data" / "raw" / "job_description.txt"
PROFILE_PATH = BASE_DIR / "screening" / "profile.json"
GAP_ANALYSIS_PATH = BASE_DIR / "screening" / "gap_analysis.json"
RESULTS_DIR = BASE_DIR / "results"

DECISION_SYSTEM_PROMPT = """
You are a Staff Engineering hiring decision-maker.
You must produce a structured hiring recommendation with explicit reasoning.

Output format (JSON):
{
  "recommendation": "strong_hire" | "hire" | "hold" | "no_hire",
  "confidence": 0.0-1.0,
  "strengths": [string],
  "gaps": [string],
  "interview_stage": "proceed_to_technical_screen" | "proceed_to_system_design" |
                     "needs_closer_look" | "decline",
  "key_question_for_next_stage": string,
  "rationale": string
}
"""


def recommend(
    client: anthropic.Anthropic,
    job_description: str,
    profile: dict,
    gaps_text: str,
    thinking_budget: int = 5000,
) -> tuple[dict, int, anthropic.types.Usage]:
    """Produce a hiring recommendation with extended thinking.

    Parameters
    ----------
    client : anthropic.Anthropic
        API client.
    job_description : str
        Full job description text.
    profile : dict
        Extracted candidate profile.
    gaps_text : str
        Skills-gap analysis prose (turn 1 of analyze_gaps.py).
    thinking_budget : int, optional
        Extended-thinking token budget (default 5000).

    Returns
    -------
    tuple[dict, int, anthropic.types.Usage]
        (recommendation, thinking_char_count, usage). No `temperature` is
        set — the API rejects it when `thinking` is enabled.
    """
    resp = client.messages.create(
        model=SONNET,
        max_tokens=8000,
        thinking={"type": "enabled", "budget_tokens": thinking_budget},
        system=DECISION_SYSTEM_PROMPT,
        messages=[{
            "role": "user",
            "content": (
                f"Job description:\n<jd>\n{job_description}\n</jd>\n\n"
                f"Candidate profile:\n<profile>\n{json.dumps(profile, indent=2)}\n</profile>\n\n"
                f"Skills gap analysis:\n<gaps>\n{gaps_text}\n</gaps>\n\n"
                f"Produce a hiring recommendation with full reasoning."
            ),
        }],
    )
    text_block = next(b for b in resp.content if b.type == "text")
    thinking_blocks = [b for b in resp.content if b.type == "thinking"]
    thinking_chars = len(thinking_blocks[0].thinking) if thinking_blocks else 0
    recommendation = parse_json_block(text_block.text)
    return recommendation, thinking_chars, resp.usage


def run(
    job_description_path: Path, profile_path: Path, gap_analysis_path: Path, out_dir: Path
) -> dict:
    """Execute the recommendation stage end-to-end and persist results.

    Parameters
    ----------
    job_description_path : Path
        Path to the job description.
    profile_path : Path
        Path to profile.json produced by extract_screen.py.
    gap_analysis_path : Path
        Path to gap_analysis.json produced by analyze_gaps.py.
    out_dir : Path
        Directory to write recommendation.json into.

    Returns
    -------
    dict
        The full payload written to recommendation.json.
    """
    job_description = job_description_path.read_text(encoding="utf-8")
    profile = json.loads(profile_path.read_text(encoding="utf-8"))
    gaps = json.loads(gap_analysis_path.read_text(encoding="utf-8"))

    client = get_client()
    print("[recommend] Producing hiring recommendation (Sonnet, extended thinking)...")
    recommendation, thinking_chars, usage = recommend(client, job_description, profile, gaps["turn1"])
    print(f"[recommend] thinking={thinking_chars} chars -> {recommendation['recommendation']}")

    out_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "recommendation": recommendation,
        "thinking_chars": thinking_chars,
        "usage": {"input_tokens": usage.input_tokens, "output_tokens": usage.output_tokens},
    }
    (out_dir / "recommendation.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"[recommend] Saved recommendation.json to {out_dir}")

    return payload


def main() -> None:
    """Run the recommendation stage against the project's default paths."""
    run(JOB_DESCRIPTION_PATH, PROFILE_PATH, GAP_ANALYSIS_PATH, RESULTS_DIR)


if __name__ == "__main__":
    main()
