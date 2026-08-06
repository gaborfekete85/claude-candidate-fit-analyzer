---
name: recommend-and-calibrate
description: >
  Produce the hiring recommendation AND the interviewer brief in
  parallel, then run a senior calibration pass. Invoke after
  analyze-gaps is complete. Runs entirely inside this interactive
  session — no ANTHROPIC_API_KEY required.
allowed-tools: [Task, Read, Write]
---

# Recommend and Calibrate Skill

Spawn these TWO subagents IN PARALLEL (single message):

## Subagent 1: Recommendation Writer (sonnet-agent)
> Read `data/raw/job_description.txt`, `screening/profile.json`, and
> `screening/gap_analysis.json`. Think carefully through the evidence, then
> produce a structured hiring recommendation as JSON: `{recommendation:
> "strong_hire"|"hire"|"hold"|"no_hire", confidence: 0.0-1.0, strengths:
> [string], gaps: [string], interview_stage:
> "proceed_to_technical_screen"|"proceed_to_system_design"|
> "needs_closer_look"|"decline", key_question_for_next_stage: string,
> rationale: string}`. Write it to `results/recommendation.json`.

## Subagent 2: Interview Brief Writer (sonnet-agent)
> Read `screening/profile.json`. Write a 3-bullet interviewer brief focused
> on the candidate's top distributed-systems tools. Save it to
> `results/interview_brief.md`.

## After both complete:
1. Spawn an `opus-agent` subagent with this instruction:
   > Read `results/recommendation.json` and `data/raw/candidate_cv.md`.
   > Think critically and challenge any assumptions before confirming or
   > revising the recommendation. Write your verdict as JSON:
   > `{calibration: "confirm"|"revise"|"escalate", final_recommendation:
   > string, reasoning: string, red_flags: [string], green_flags:
   > [string]}` to `results/calibration.json`.
2. Read all three result files -> write `results/summary.md`.
