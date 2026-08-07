---
name: fetch-job-description
description: >
  Fetch a job posting from a public URL (including LinkedIn) and
  extract just the job description text into
  data/raw/job_description.txt. Optional step 0 before extract-screen,
  for when you have a link instead of pasted text. Runs entirely
  inside this interactive session — no ANTHROPIC_API_KEY required.
disable-model-invocation: false
allowed-tools: [Task, Read]
context: fork
---

# Fetch Job Description Skill — $ARGUMENTS

Step 0 of the pipeline, optional. Use this when you have a job posting
URL instead of pasted text.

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
3. Spawn a `haiku-agent` subagent (Task tool) with this instruction:
   > Fetch `<url>` (the URL from step 2, rewritten if it was LinkedIn)
   > using the WebFetch tool, asking it to return the full page content
   > as completely as possible.
   > From that content, extract ONLY the actual job posting text — title,
   > company, responsibilities, requirements, benefits — as close to
   > verbatim as possible. Strip site navigation, cookie banners, ads,
   > "apply now" buttons, related/similar job listings, footer
   > boilerplate, and (for LinkedIn pages specifically) any embedded
   > sign-in/login prompt text mixed into the page content.
   > If the fetched content is a login page, paywall, CAPTCHA, or is
   > otherwise clearly not the job posting itself (e.g. contains "sign in
   > to continue" with no actual posting text alongside it, is a generic
   > homepage, or is suspiciously short) — do NOT write anything. Instead
   > report back that the URL isn't directly accessible and why.
   > Otherwise, write the cleaned job description text to
   > `data/raw/job_description.txt`, overwriting any existing content.
   > Report back the job title/company found (or the failure reason) and
   > a word count.
4. Read `data/raw/job_description.txt` yourself and print the first few
   lines plus a word count to the console, so the extraction can be
   sanity-checked before running `/extract-screen` on top of it.

## Constraints
- No `ANTHROPIC_API_KEY` needed — this uses your interactive session's subscription-billed usage
- Most public job boards work directly via WebFetch on the URL as given
- **LinkedIn specifically**: the normal job page requires a login session, so this skill rewrites LinkedIn URLs to `jobs-guest/jobs/api/jobPosting/{id}` — the unauthenticated "guest" endpoint that backs LinkedIn's own public, search-engine-indexable job pages. This is a known-working technique, not something LinkedIn documents or endorses as a public API. LinkedIn's User Agreement (§8.2) prohibits automated data extraction generally, regardless of whether a given endpoint happens to require login — this project uses it only for single, user-initiated lookups of one job at a time, never bulk or repeated crawling. If LinkedIn changes or removes this endpoint, or you want to stay strictly within documented API surfaces, paste the job text manually instead.
- If the subagent reports it couldn't access real job content, stop and tell the user rather than leaving stale or empty data in place
