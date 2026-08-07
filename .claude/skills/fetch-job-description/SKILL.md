---
name: fetch-job-description
description: >
  Fetch a job posting from a public URL and extract just the job
  description text into data/raw/job_description.txt. Optional step 0
  before extract-screen, for when you have a link instead of pasted
  text. Runs entirely inside this interactive session — no
  ANTHROPIC_API_KEY required.
disable-model-invocation: false
allowed-tools: [Task, Read]
context: fork
---

# Fetch Job Description Skill — $ARGUMENTS

Step 0 of the pipeline, optional. Use this when you have a job posting
URL instead of pasted text.

## Steps (execute in order)
1. Treat `$ARGUMENTS` as the job posting URL. If empty, ask the user for the URL before proceeding.
2. Spawn a `haiku-agent` subagent (Task tool) with this instruction:
   > Fetch `<url>` using the WebFetch tool, asking it to return the full
   > page content as completely as possible.
   > From that content, extract ONLY the actual job posting text — title,
   > company, responsibilities, requirements, benefits — as close to
   > verbatim as possible. Strip site navigation, cookie banners, ads,
   > "apply now" buttons, related/similar job listings, and footer
   > boilerplate.
   > If the fetched content is a login page, paywall, CAPTCHA, or is
   > otherwise clearly not the job posting itself (e.g. contains "sign in
   > to continue", is a generic homepage, or is suspiciously short) — do
   > NOT write anything. Instead report back that the URL isn't directly
   > accessible and why.
   > Otherwise, write the cleaned job description text to
   > `data/raw/job_description.txt`, overwriting any existing content.
   > Report back the job title/company found (or the failure reason) and
   > a word count.
3. Read `data/raw/job_description.txt` yourself and print the first few
   lines plus a word count to the console, so the extraction can be
   sanity-checked before running `/extract-screen` on top of it.

## Constraints
- No `ANTHROPIC_API_KEY` needed — this uses your interactive session's subscription-billed usage
- Public URLs only. Login-gated postings (most LinkedIn job links, for example) will fail — WebFetch cannot authenticate, so paste those manually into `data/raw/job_description.txt` instead
- If the subagent reports it couldn't access real job content, stop and tell the user rather than leaving stale or empty data in place
