# Claude Interview Screening Pipeline (claude-subscription branch)

A multi-model technical interview screening workflow that runs entirely
inside an interactive [Claude Code](https://docs.claude.com/en/docs/claude-code)
session — billed against your **Claude subscription**, not the metered
Anthropic API. No `ANTHROPIC_API_KEY`, no Python, no pip install.

> Looking for the API-key / metered-billing version instead — the one with
> testable Python scripts calling `anthropic.Anthropic()` directly? See the
> [`main`](../../tree/main) branch.

## Pipeline

0. **fetch-job-description** (`haiku-agent`, optional) — fetch a job posting URL and extract just the JD text into `data/raw/job_description.txt`. Works on public job boards directly, and on LinkedIn via its unauthenticated guest job-posting endpoint (see the skill's own Constraints section for the caveat on that — it's a known-working technique, not a documented API, used only for single lookups).
1. **extract-screen** (`haiku-agent`) — extract a structured candidate profile, run a pass/fail triage against the minimum bar
2. **analyze-gaps** (`sonnet-agent`) — identify the top skills gaps and whether the most critical one disqualifies the candidate
3. **recommend-and-calibrate** (`sonnet-agent` x2 in parallel, then `opus-agent`) — produce a hiring recommendation and interviewer brief in parallel, then a senior calibration pass

Each stage is a Claude Code skill (`.claude/skills/*/SKILL.md`) that
delegates the actual model work to a model-tier subagent
(`.claude/agents/haiku-agent.md`, `sonnet-agent.md`, `opus-agent.md`) via
the Task tool — preserving the same cheap-triage / balanced-analysis /
deep-reasoning routing as the API version, but paid for by your
subscription's included usage instead of per-token billing.

## Setup

```bash
git clone <this-repo-url>
cd job-research-with-claude-skills
git checkout claude-subscription
```

That's it — no virtual environment, no dependencies. You do need a Claude
subscription (Pro or Max) and `claude` logged in with that account rather
than an API key.

## Usage

1. Put the candidate's CV in `data/raw/candidate_cv.md`.
2. From the project folder, start an interactive session:
   ```bash
   claude
   ```
3. Get the job description in place, then run the pipeline in order:
   ```
   /fetch-job-description https://company.com/careers/some-role   # or paste text into data/raw/job_description.txt yourself
   /extract-screen
   /analyze-gaps
   /recommend-and-calibrate
   ```
4. Read `results/summary.md` for the final synthesized output (also see `screening/*.json` and `results/*.json` for intermediate artifacts).
