# Claude Interview Screening Pipeline

A multi-model technical interview screening workflow built on the raw
[Anthropic SDK](https://github.com/anthropics/anthropic-sdk-python) and
[Claude Code skills](https://docs.claude.com/en/docs/claude-code) — no
LangChain/LangGraph. Given a job description and a candidate CV, it routes
work across Haiku, Sonnet, and Opus to produce a structured hiring
recommendation.

## Pipeline

1. **extract-screen** (Haiku) — extract a structured candidate profile, run a pass/fail triage against the minimum bar
2. **analyze-gaps** (Sonnet, multi-turn) — identify the top skills gaps and whether the most critical one disqualifies the candidate
3. **recommend-and-calibrate** (Sonnet extended thinking + Opus adaptive thinking) — produce a hiring recommendation and interviewer brief in parallel, then a senior calibration pass

Each stage is a small, independently testable Python script (`extract_screen.py`,
`analyze_gaps.py`, `recommend.py`, `interview_brief.py`, `calibrate.py`)
orchestrated by a Claude Code skill (`.claude/skills/*/SKILL.md`). Shared
model routing and JSON parsing live in `common.py`.

## Setup

```bash
git clone <this-repo-url>
cd job-research-with-claude-skills

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

export ANTHROPIC_API_KEY="sk-ant-..."
```

## Usage

1. Put the job posting text in `data/raw/job_description.txt` and the candidate's CV in `data/raw/candidate_cv.md`.
2. Run the three stages in order:
   - In Claude Code, open this folder and run `/extract-screen`, then `/analyze-gaps`, then `/recommend-and-calibrate`.
   - Or run the scripts directly:
     ```bash
     python3 extract_screen.py
     python3 analyze_gaps.py
     python3 recommend.py && python3 interview_brief.py   # can run in parallel
     python3 calibrate.py
     ```
3. Read `results/summary.md` for the final synthesized output (also see `screening/*.json` and `results/*.json` for intermediate artifacts).

## Tests

```bash
python3 -m pytest tests/
```

All tests run offline against a fake Anthropic client (`tests/_fakes.py`) — no API key or network access needed.
