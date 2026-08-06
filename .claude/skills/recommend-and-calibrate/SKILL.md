---
name: recommend-and-calibrate
description: >
  Produce the hiring recommendation AND the interviewer brief in
  parallel, then run a senior calibration pass. Invoke after
  analyze-gaps is complete.
allowed-tools: [Task, Read, Write, Bash(python3:*)]
---

# Recommend and Calibrate Skill

Spawn these TWO subagents IN PARALLEL (single message):

## Subagent 1: Recommendation Writer
- Run: `python3 recommend.py`
- Loads screening/profile.json + screening/gap_analysis.json + data/raw/job_description.txt
- Sonnet + extended thinking (budget_tokens=5000) -> results/recommendation.json

## Subagent 2: Interview Brief Writer
- Run: `python3 interview_brief.py`
- Loads screening/profile.json
- Sonnet streaming, 3 bullet points -> results/interview_brief.md

## After both complete:
1. Run: `python3 calibrate.py` — Opus + adaptive thinking, reads results/recommendation.json + data/raw/candidate_cv.md -> results/calibration.json
2. Read all three result files -> write results/summary.md
