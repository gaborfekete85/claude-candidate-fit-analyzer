"""Senior calibration pass with adaptive thinking (Opus).

Self-contained script — runs after both recommend-and-calibrate subagents
complete:
- Reads results/recommendation.json and the candidate CV.
- Calls Opus with adaptive thinking to challenge or confirm the recommendation.
- Writes results/calibration.json.
"""

from __future__ import annotations

import json
from pathlib import Path

import anthropic

from common import OPUS, get_client, parse_json_block

BASE_DIR = Path(__file__).resolve().parent
RECOMMENDATION_PATH = BASE_DIR / "results" / "recommendation.json"
CANDIDATE_CV_PATH = BASE_DIR / "data" / "raw" / "candidate_cv.md"
RESULTS_DIR = BASE_DIR / "results"

CALIBRATION_SYSTEM_PROMPT = (
    "You are a VP of Engineering conducting a final calibration review. "
    "You have received a recommendation below. Challenge any assumptions. "
    'Reply in JSON matching this schema: {"calibration": "confirm"|"revise"|"escalate", '
    '"final_recommendation": string, "reasoning": string, '
    '"red_flags": [string], "green_flags": [string]}'
)


def calibrate(
    client: anthropic.Anthropic, recommendation: dict, candidate_cv: str, effort: str = "medium"
) -> dict:
    """Run the Opus adaptive-thinking calibration pass.

    Parameters
    ----------
    client : anthropic.Anthropic
        API client.
    recommendation : dict
        The hiring recommendation produced by recommend.py.
    candidate_cv : str
        Full candidate CV text.
    effort : str, optional
        Adaptive-thinking effort level (default "medium").

    Returns
    -------
    dict
        The parsed calibration verdict.
    """
    resp = client.messages.create(
        model=OPUS,
        max_tokens=4096,
        thinking={"type": "adaptive"},
        output_config={"effort": effort},
        system=CALIBRATION_SYSTEM_PROMPT,
        messages=[{
            "role": "user",
            "content": (
                f"Recommendation:\n{json.dumps(recommendation, indent=2)}\n\n"
                f"Original CV:\n{candidate_cv}\n\n"
                f"Calibrate this recommendation. Be critical."
            ),
        }],
    )
    text_blocks = [b for b in resp.content if b.type == "text"]
    if not text_blocks:
        raise ValueError("Opus calibration returned no text block")
    return parse_json_block(text_blocks[0].text)


def run(recommendation_path: Path, candidate_cv_path: Path, out_dir: Path) -> dict:
    """Execute the calibration stage end-to-end and persist the result.

    Parameters
    ----------
    recommendation_path : Path
        Path to recommendation.json produced by recommend.py.
    candidate_cv_path : Path
        Path to the candidate's CV.
    out_dir : Path
        Directory to write calibration.json into.

    Returns
    -------
    dict
        The parsed calibration verdict.
    """
    payload = json.loads(recommendation_path.read_text(encoding="utf-8"))
    candidate_cv = candidate_cv_path.read_text(encoding="utf-8")

    client = get_client()
    print("[calibrate] Running senior calibration (Opus, adaptive thinking)...")
    calibration = calibrate(client, payload["recommendation"], candidate_cv)
    print(f"[calibrate] calibration={calibration['calibration']!r}")

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "calibration.json").write_text(json.dumps(calibration, indent=2), encoding="utf-8")
    print(f"[calibrate] Saved calibration.json to {out_dir}")

    return calibration


def main() -> None:
    """Run the calibration stage against the project's default paths."""
    run(RECOMMENDATION_PATH, CANDIDATE_CV_PATH, RESULTS_DIR)


if __name__ == "__main__":
    main()
