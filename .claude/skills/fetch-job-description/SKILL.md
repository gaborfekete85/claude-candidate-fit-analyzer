---
name: fetch-job-description
description: >
  Fetch a job posting from a public URL (including LinkedIn) and
  extract just the job description text into
  data/raw/job_description.txt, verbatim. Optional step 0 before
  extract-screen, for when you have a link instead of pasted text.
  Runs entirely inside this interactive session — no
  ANTHROPIC_API_KEY required.
disable-model-invocation: false
allowed-tools: [Task, Read, Write, mcp__Claude_Browser__preview_start, mcp__Claude_Browser__get_page_text]
context: fork
---

# Fetch Job Description Skill — $ARGUMENTS

Step 0 of the pipeline, optional. Use this when you have a job posting
URL instead of pasted text.

**Do not use the `WebFetch` tool for this skill.** `WebFetch` always
routes fetched content through an internal summarizing model before
returning it — even with an explicit "return this verbatim" instruction,
it still paraphrases, condenses, and invents its own section headers.
Use the Browser tool instead, which extracts the actual rendered page
text with no LLM rewriting step in between.

## Steps (execute in order)
1. Treat `$ARGUMENTS` as the job posting URL. If empty, ask the user for the URL before proceeding.
2. If the URL's host is `linkedin.com` (or a country subdomain like
   `ch.linkedin.com`), rewrite it to the guest job-posting endpoint
   before fetching — the normal `/jobs/view/...` and
   `/jobs/search-results/...` pages require a login session and return
   a sign-in wall instead of content:
   - Extract the numeric job ID from `currentJobId=<id>` in the query
     string if present, otherwise from the trailing numeric segment of
     the URL path (the digits at the end of a
     `/jobs/view/<slug>-<id>` URL, or the `<id>` segment of a
     `/jobs-guest/jobs/api/jobPosting/<id>` URL).
   - Rewrite the URL to: `https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/<id>`
   - Non-LinkedIn URLs pass through unchanged.
3. Open the URL yourself with `mcp__Claude_Browser__preview_start`
   (pass the URL directly), then call `mcp__Claude_Browser__get_page_text`
   to get the actual rendered page text — this is the raw, verbatim
   content, not a model's summary of it.
4. Write that raw text to a scratch file: `screening/_raw_fetch.txt`.
5. Spawn a `haiku-agent` subagent (Task tool) with this instruction:
   > Read `screening/_raw_fetch.txt`. It is the verbatim text of a
   > fetched web page. Extract ONLY the actual job posting content —
   > title, company, location, compensation, responsibilities,
   > requirements, benefits — keeping the original wording, section
   > names, and structure exactly as they appear. Do NOT paraphrase,
   > summarize, condense, or invent your own headers.
   > Strip only clearly non-posting site chrome: navigation menus,
   > cookie banners, "Apply / Save / Report this job" buttons, "See who
   > has hired/applied", "Referrals increase your chances...", related
   > or similar job listings, and login/sign-in prompts.
   > If the page content is a login wall, paywall, or otherwise not a
   > real job posting (no responsibilities/requirements text present at
   > all) — do NOT write anything. Instead report back that the URL
   > isn't directly accessible and why.
   > Otherwise, write the cleaned (but still verbatim) job description
   > text to `data/raw/job_description.txt`, overwriting any existing
   > content.
   > Report back the job title/company found (or the failure reason) and
   > a word count.
6. Read `data/raw/job_description.txt` yourself and print the first few
   lines plus a word count to the console, so the extraction can be
   sanity-checked before running `/extract-screen` on top of it.

## Constraints
- No `ANTHROPIC_API_KEY` needed — this uses your interactive session's subscription-billed usage
- Requires the Browser tool to be available in this Claude Code environment (it's part of this interactive app; a bare terminal `claude` session without that MCP server configured won't have it — in that case, paste the job text manually instead of using this skill)
- **LinkedIn specifically**: the normal job page requires a login session, so this skill rewrites LinkedIn URLs to `jobs-guest/jobs/api/jobPosting/{id}` — the unauthenticated "guest" endpoint that backs LinkedIn's own public, search-engine-indexable job pages. This is a known-working technique, not something LinkedIn documents or endorses as a public API. LinkedIn's User Agreement (§8.2) prohibits automated data extraction generally, regardless of whether a given endpoint happens to require login — this project uses it only for single, user-initiated lookups of one job at a time, never bulk or repeated crawling. If LinkedIn changes or removes this endpoint, or you want to stay strictly within documented API surfaces, paste the job text manually instead.
- If the subagent reports it couldn't access real job content, stop and tell the user rather than leaving stale or empty data in place
- `screening/_raw_fetch.txt` is a temporary scratch file (gitignored) — it's overwritten on every run, not a persistent artifact
