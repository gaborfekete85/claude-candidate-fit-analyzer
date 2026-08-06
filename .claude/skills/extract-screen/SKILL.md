---
name: extract-screen
description: >
  Extract a structured candidate profile from a CV and run a fast
  pass/fail triage against the job's minimum bar. Invoke when a new
  job description + CV pair is ready to be screened.
disable-model-invocation: false
allowed-tools: [Read, Bash(python3:*), Write]
context: fork
---

# Extract & Screen Skill — $ARGUMENTS

## Python execution
ALWAYS run Python via: `python3`

Example: `python3 extract_screen.py`

## Steps (execute in order)
1. Confirm `data/raw/job_description.txt` and `data/raw/candidate_cv.md` exist; ask before proceeding if either is missing.
2. Run: `python3 extract_screen.py`
3. The script must:
   - Call Haiku with a locked JSON schema to extract the candidate profile.
   - Call Haiku again for a pass/fail triage against the minimum bar.
   - Save the profile -> screening/profile.json
   - Save the triage result -> screening/triage.json
4. Print the candidate name, seniority level, and triage result.

## Constraints
- `ANTHROPIC_API_KEY` must be set in the environment — never paste it inline
- Model: Haiku only (cheap triage/extraction tier — see `common.route`)
- If triage returns "fail", stop the pipeline here and report why
