# Interview Screening Workflow

## Project context
- Workflow: multi-model technical interview screening pipeline (Anthropic API)
- Sample inputs: TWINT Senior Software Engineer JD, candidate CV
- Stack: `anthropic` Python SDK
- Python 3.11+  |  python env at: /opt/homebrew/bin/python3

## Constraints  <- hard guardrails
- NEVER commit ANTHROPIC_API_KEY to git — read from environment only
- ALWAYS route by task complexity: Haiku for triage, Sonnet for analysis, Opus for final decisions (see `common.route`)
- Extended/adaptive thinking calls MUST omit `temperature` — the API raises 400 if both are set
- Log token usage for every stage that calls the API
- Never hardcode paths - use pathlib.Path
- Always use tests; mock the Anthropic client, never call the live API in tests

## Code conventions
- Type hints on all functions
- Docstrings: NumPy format
- Shared model routing / JSON parsing lives in `common.py` — do not duplicate

## Available commands
- Test: `python3 -m pytest tests/`
- Run full pipeline (needs ANTHROPIC_API_KEY set):
  `python3 extract_screen.py && python3 analyze_gaps.py && python3 recommend.py && python3 interview_brief.py && python3 calibrate.py`
