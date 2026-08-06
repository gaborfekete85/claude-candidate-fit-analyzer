"""Structured candidate-profile extraction and minimum-bar triage.

Self-contained script:
- Reads the candidate CV from data/raw/candidate_cv.md.
- Calls Haiku with a locked JSON schema to extract a structured profile.
- Calls Haiku again for a fast pass/fail triage against the minimum bar.
- Writes screening/profile.json and screening/triage.json.
"""

from __future__ import annotations

import json
from pathlib import Path

import anthropic

from common import HAIKU, get_client, parse_json_block

BASE_DIR = Path(__file__).resolve().parent
CANDIDATE_CV_PATH = BASE_DIR / "data" / "raw" / "candidate_cv.md"
SCREENING_DIR = BASE_DIR / "screening"

MINIMUM_BAR = "10+ years experience, Java/Java EE expert, distributed systems experience."

EXTRACTION_SYSTEM_PROMPT = """
You are a technical recruiter data-extraction engine.
You MUST respond with valid JSON only — no markdown fences, no prose, no explanation.
Never add keys that are not in the schema.

Output JSON schema:
{
  "name": string,
  "years_experience": integer,
  "primary_language": string,
  "distributed_systems_tools": [string],
  "cloud_platforms": [string],
  "has_kafka_experience": boolean,
  "has_kubernetes_experience": boolean,
  "highest_throughput_mentioned": string,
  "open_source_contributions": boolean,
  "seniority_level": "junior" | "mid" | "senior" | "staff" | "principal"
}
"""

TRIAGE_SYSTEM_PROMPT = "Reply with only 'pass' or 'fail'. No other text."


def extract_profile(client: anthropic.Anthropic, candidate_cv: str) -> dict:
    """Extract a structured candidate profile from a CV via Haiku.

    Parameters
    ----------
    client : anthropic.Anthropic
        API client.
    candidate_cv : str
        Full CV text.

    Returns
    -------
    dict
        The parsed candidate profile, matching EXTRACTION_SYSTEM_PROMPT's schema.
    """
    resp = client.messages.create(
        model=HAIKU,
        max_tokens=512,
        system=EXTRACTION_SYSTEM_PROMPT,
        messages=[{
            "role": "user",
            "content": f"Extract the structured profile from this CV:\n\n{candidate_cv}",
        }],
        temperature=0,
    )
    return parse_json_block(resp.content[0].text)


def triage(client: anthropic.Anthropic, profile: dict, minimum_bar: str) -> str:
    """Run a fast pass/fail triage against a minimum bar description.

    Parameters
    ----------
    client : anthropic.Anthropic
        API client.
    profile : dict
        Extracted candidate profile.
    minimum_bar : str
        Plain-text description of the role's minimum requirements.

    Returns
    -------
    str
        Either "pass" or "fail".
    """
    resp = client.messages.create(
        model=HAIKU,
        max_tokens=16,
        system=TRIAGE_SYSTEM_PROMPT,
        messages=[{
            "role": "user",
            "content": (
                f"Job requires: {minimum_bar}\n"
                f"Candidate profile:\n{json.dumps(profile, indent=2)}\n\n"
                f"Does the candidate meet the minimum bar?"
            ),
        }],
        temperature=0,
    )
    result = resp.content[0].text.strip().lower()
    if "pass" in result:
        return "pass"
    if "fail" in result:
        return "fail"
    raise ValueError(f"Unexpected triage result: {result!r}")


def run(candidate_cv_path: Path, out_dir: Path, minimum_bar: str = MINIMUM_BAR) -> dict:
    """Execute extraction + triage end-to-end and persist results.

    Parameters
    ----------
    candidate_cv_path : Path
        Path to the candidate's CV.
    out_dir : Path
        Directory to write profile.json and triage.json into.
    minimum_bar : str, optional
        Minimum bar description for the triage step.

    Returns
    -------
    dict
        {"profile": ..., "triage": ...}
    """
    candidate_cv = candidate_cv_path.read_text(encoding="utf-8")
    client = get_client()

    print("[extract_screen] Extracting candidate profile (Haiku)...")
    profile = extract_profile(client, candidate_cv)
    print(f"[extract_screen] Candidate: {profile.get('name')} | Level: {profile.get('seniority_level')}")

    print("[extract_screen] Running triage check (Haiku)...")
    triage_result = triage(client, profile, minimum_bar)
    print(f"[extract_screen] Triage result: {triage_result}")

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "profile.json").write_text(json.dumps(profile, indent=2), encoding="utf-8")
    (out_dir / "triage.json").write_text(
        json.dumps({"result": triage_result, "minimum_bar": minimum_bar}, indent=2),
        encoding="utf-8",
    )
    print(f"[extract_screen] Saved profile.json and triage.json to {out_dir}")

    return {"profile": profile, "triage": triage_result}


def main() -> None:
    """Run extraction + triage against the project's default paths."""
    run(CANDIDATE_CV_PATH, SCREENING_DIR)


if __name__ == "__main__":
    main()
