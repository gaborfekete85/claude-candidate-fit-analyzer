---
name: extract-screen
description: >
  Extract a structured candidate profile from a CV and run a fast
  pass/fail triage against the job's minimum bar. Invoke when a new
  job description + CV pair is ready to be screened. Runs entirely
  inside this interactive session — no ANTHROPIC_API_KEY required.
disable-model-invocation: false
allowed-tools: [Task, Read, Write]
context: fork
---

# Extract & Screen Skill — $ARGUMENTS

This skill runs inside your interactive Claude Code session, billed
against your Claude subscription — not the metered API.

## Steps (execute in order)
1. Confirm `data/raw/job_description.txt` and `data/raw/candidate_cv.md` exist; ask before proceeding if either is missing.
2. Read `data/raw/job_description.txt` yourself and derive the minimum bar for
   this specific role — years of experience, core language/stack, and 2-4
   other must-have requirements pulled directly from the JD text (not a
   fixed template). This bar must reflect what the JD actually asks for,
   whatever domain it's in (backend/distributed systems, AI/LLM engineering,
   frontend, etc.).
3. Spawn a `haiku-agent` subagent (Task tool) with this instruction:
   > Read `data/raw/candidate_cv.md`. Extract a structured candidate profile
   > as JSON matching this schema: `{name, years_experience,
   > primary_language, key_skills: [string], open_source_contributions:
   > bool, seniority_level: "junior"|"mid"|"senior"|"staff"|"principal"}`.
   > `key_skills` should list the CV's most relevant tools/technologies/
   > experience, not a fixed predetermined list. Write it to
   > `screening/profile.json`.
   > Then, given that profile and this minimum bar: "<bar derived in step
   > 2>" — decide pass or fail against that specific bar. Write
   > `{"result": "pass"|"fail", "minimum_bar": "..."}` to
   > `screening/triage.json`.
   > Report back the candidate name, seniority level, and triage result.
4. Print the candidate name, seniority level, and triage result from the subagent's report.

## Constraints
- No `ANTHROPIC_API_KEY` needed — this uses your interactive session's subscription-billed usage
- If triage returns "fail", stop the pipeline here and report why
