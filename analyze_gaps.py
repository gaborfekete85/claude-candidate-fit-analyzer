"""Multi-turn skills-gap analysis between a job description and a candidate.

Self-contained script:
- Reads job_description.txt, candidate_cv.md, and screening/profile.json.
- Turn 1 (Sonnet): identifies the top skills gaps.
- Turn 2 (Sonnet, same history): asks whether the most critical gap disqualifies.
- Writes screening/gap_analysis.md (prose) and screening/gap_analysis.json
  (both turns + full history, for the recommend stage to consume).
"""

from __future__ import annotations

import json
from pathlib import Path

import anthropic

from common import SONNET, get_client

BASE_DIR = Path(__file__).resolve().parent
JOB_DESCRIPTION_PATH = BASE_DIR / "data" / "raw" / "job_description.txt"
CANDIDATE_CV_PATH = BASE_DIR / "data" / "raw" / "candidate_cv.md"
PROFILE_PATH = BASE_DIR / "screening" / "profile.json"
SCREENING_DIR = BASE_DIR / "screening"

ANALYSIS_SYSTEM_PROMPT = """
You are a senior technical recruiter evaluating a candidate for the role in
the job description. Be specific and evidence-based. Reference the CV and
job description directly in your answers. Keep each response under 200 words.
"""


def run_gap_analysis(
    client: anthropic.Anthropic, job_description: str, candidate_cv: str
) -> tuple[str, str, list[dict]]:
    """Run the two-turn skills-gap conversation.

    Parameters
    ----------
    client : anthropic.Anthropic
        API client.
    job_description : str
        Full job description text.
    candidate_cv : str
        Full candidate CV text.

    Returns
    -------
    tuple[str, str, list[dict]]
        (turn1_text, turn2_text, history) — history is the full message list
        including both assistant turns, reusable by later pipeline stages.
    """
    history: list[dict] = [{
        "role": "user",
        "content": (
            f"Here is our job description:\n<jd>\n{job_description}\n</jd>\n\n"
            f"Here is the candidate CV:\n<cv>\n{candidate_cv}\n</cv>\n\n"
            f"Identify the top 3 skills gaps between the JD requirements and this candidate."
        ),
    }]
    resp1 = client.messages.create(
        model=SONNET, max_tokens=512, system=ANALYSIS_SYSTEM_PROMPT,
        messages=history, temperature=0,
    )
    turn1_text = resp1.content[0].text
    history.append({"role": "assistant", "content": turn1_text})

    history.append({
        "role": "user",
        "content": "Does the most critical gap disqualify the candidate? Reply in 3 bullet points.",
    })
    resp2 = client.messages.create(
        model=SONNET, max_tokens=256, system=ANALYSIS_SYSTEM_PROMPT,
        messages=history, temperature=0,
    )
    turn2_text = resp2.content[0].text
    history.append({"role": "assistant", "content": turn2_text})

    return turn1_text, turn2_text, history


def run(
    job_description_path: Path, candidate_cv_path: Path, profile_path: Path, out_dir: Path
) -> dict:
    """Execute the gap analysis end-to-end and persist results.

    Parameters
    ----------
    job_description_path : Path
        Path to the job description.
    candidate_cv_path : Path
        Path to the candidate's CV.
    profile_path : Path
        Path to the profile.json produced by extract_screen.py.
    out_dir : Path
        Directory to write gap_analysis.md and gap_analysis.json into.

    Returns
    -------
    dict
        {"turn1": ..., "turn2": ...}
    """
    job_description = job_description_path.read_text(encoding="utf-8")
    candidate_cv = candidate_cv_path.read_text(encoding="utf-8")
    profile = json.loads(profile_path.read_text(encoding="utf-8"))

    client = get_client()
    candidate_name = profile.get("name", "candidate")
    print(f"[analyze_gaps] Running multi-turn gap analysis for {candidate_name} (Sonnet)...")
    turn1_text, turn2_text, history = run_gap_analysis(client, job_description, candidate_cv)

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "gap_analysis.md").write_text(
        f"# Skills Gap Analysis — {candidate_name}\n\n"
        f"## Top gaps\n\n{turn1_text}\n\n## Disqualification check\n\n{turn2_text}\n",
        encoding="utf-8",
    )
    (out_dir / "gap_analysis.json").write_text(
        json.dumps({"turn1": turn1_text, "turn2": turn2_text, "history": history}, indent=2),
        encoding="utf-8",
    )
    print(f"[analyze_gaps] Saved gap_analysis.md and gap_analysis.json to {out_dir}")

    return {"turn1": turn1_text, "turn2": turn2_text}


def main() -> None:
    """Run gap analysis against the project's default paths."""
    run(JOB_DESCRIPTION_PATH, CANDIDATE_CV_PATH, PROFILE_PATH, SCREENING_DIR)


if __name__ == "__main__":
    main()
