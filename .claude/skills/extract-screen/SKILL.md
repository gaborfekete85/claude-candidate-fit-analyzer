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
2. Spawn a `haiku-agent` subagent (Task tool) with this instruction:
   > Read `data/raw/candidate_cv.md`. Extract a structured candidate profile
   > as JSON matching this schema: `{name, years_experience,
   > primary_language, distributed_systems_tools: [string],
   > cloud_platforms: [string], has_kafka_experience: bool,
   > has_kubernetes_experience: bool, highest_throughput_mentioned:
   > string|null, open_source_contributions: bool, seniority_level:
   > "junior"|"mid"|"senior"|"staff"|"principal"}`. Write it to
   > `screening/profile.json`.
   > Then, given that profile and this minimum bar: "10+ years experience,
   > Java/Java EE expert, distributed systems experience" — decide pass or
   > fail. Write `{"result": "pass"|"fail", "minimum_bar": "..."}` to
   > `screening/triage.json`.
   > Report back the candidate name, seniority level, and triage result.
3. Print the candidate name, seniority level, and triage result from the subagent's report.

## Constraints
- No `ANTHROPIC_API_KEY` needed — this uses your interactive session's subscription-billed usage
- If triage returns "fail", stop the pipeline here and report why
