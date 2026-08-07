---
name: analyze-gaps
description: >
  Run a multi-turn skills-gap analysis between the job description and
  the extracted candidate profile. Invoke after extract-screen has
  produced a passing triage. Runs entirely inside this interactive
  session — no ANTHROPIC_API_KEY required.
allowed-tools: [Task, Read, Write]
---

# Analyze Gaps Skill

## Current project state  <- LIVE at invocation time
- Triage result:
  !`cat screening/triage.json 2>/dev/null || echo "extract-screen not run yet"`

## Steps
1. If `triage.json` shows `"fail"`, stop and confirm with the user before continuing.
2. Spawn a `opus-agent` subagent (Task tool) with this instruction:
   > Read `data/raw/job_description.txt` and `data/raw/candidate_cv.md`.
   > Step 1: identify the top 3 skills gaps between the JD requirements and
   > this candidate — be specific and evidence-based, under 200 words.
   > Step 2: given that analysis, decide whether the most critical gap
   > disqualifies the candidate — reply in 3 bullet points.
   > Step 3: list the specific skills/technologies/requirements the JD
   > states as important that are absent from the candidate's background —
   > short phrases (2-5 words each), not full sentences. Empty list if
   > nothing is missing.
   > Write all three to `screening/gap_analysis.md` under headers
   > `## Top gaps (turn1: Identify skills gaps)`, `## Disqualification check (turn2: Does turn1 disqualifies?)`, and `## Missing skills`
   > (as a bullet list). Also write `screening/gap_analysis.json` as
   > `{"turn1": "<step 1 text>", "assistant": "Is the most critical gap
   > from turn1 disqualifying?", "turn2": "<step 2 text>", "missing_skills":
   > [string]}` — the "assistant" field is a fixed label documenting what
   > question step 2 is answering, not something you need to generate.
   > Report back the top gaps, the disqualification verdict, and the
   > missing skills list.
3. Read `screening/gap_analysis.json` yourself and print its full contents
   to the console verbatim, so the gaps are visible at a glance without
   opening the file. Then summarize the top gaps, disqualification
   verdict, and missing skills in prose.
