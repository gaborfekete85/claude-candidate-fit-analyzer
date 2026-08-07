# Interview Screening Workflow (claude-subscription branch)

## Project context
- Workflow: multi-model technical interview screening pipeline
- Sample inputs: TWINT Senior Software Engineer JD, candidate CV
- Runs entirely inside this interactive Claude Code session — billed
  against your Claude subscription, not the metered Anthropic API. No
  Python, no `ANTHROPIC_API_KEY`. For the API-key/metered-billing version
  with testable Python scripts, see the `main` branch.

## Constraints  <- hard guardrails
- NEVER shell out to the Anthropic API from this branch — all model work happens via Task-tool subagents in this session
- ALWAYS route by task complexity via the matching subagent: `haiku-agent` for extraction/triage, `sonnet-agent` for analysis, `opus-agent` for final calibration (see `.claude/agents/`)
- Never hardcode paths in subagent instructions — always relative to the project root
- Skills write intermediate state to `screening/` and final output to `results/` so later skills/subagents can pick it up by reading those files

## Code conventions
- No production Python on this branch — pipeline logic lives entirely in `.claude/skills/*/SKILL.md` and `.claude/agents/*.md`
- Keep subagent instructions self-contained: input files to read, exact output schema, exact output path

## Available commands
- Run the full pipeline: open this folder, run `claude`, then in sequence:
  `/fetch-job-description <url>` (optional, step 0) -> `/extract-screen` -> `/analyze-gaps` -> `/recommend-and-calibrate`
- `/fetch-job-description` works on public job boards directly, and on LinkedIn via the unauthenticated `jobs-guest/jobs/api/jobPosting/{id}` endpoint (see the skill's Constraints section for why that's a known-working technique, not a documented LinkedIn API, and used only for single lookups)
