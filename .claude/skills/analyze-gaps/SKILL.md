---
name: analyze-gaps
description: >
  Run a multi-turn skills-gap analysis between the job description and
  the extracted candidate profile. Invoke after extract-screen has
  produced a passing triage.
allowed-tools: [Read, Bash(python3:*), Write]
---

# Analyze Gaps Skill

## Current project state  <- LIVE at invocation time
- Triage result:
  !`cat screening/triage.json 2>/dev/null || echo "extract-screen not run yet"`

- Candidate profile:
  !`cat screening/profile.json 2>/dev/null || echo "extract-screen not run yet"`

## Steps
1. If `triage.json` shows `"fail"`, stop and confirm with the user before continuing.
2. Run: `python3 analyze_gaps.py`
3. The script must:
   - Turn 1 (Sonnet): identify the top 3 skills gaps between JD and CV.
   - Turn 2 (Sonnet, same history): ask whether the most critical gap disqualifies the candidate.
   - Save prose -> screening/gap_analysis.md
   - Save raw turns + full history -> screening/gap_analysis.json
4. Print the top gaps and the disqualification verdict.
