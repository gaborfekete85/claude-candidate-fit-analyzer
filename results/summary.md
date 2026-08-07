# Screening Summary — Gabor Fekete → Exeon Analytics, Senior AI Engineer

> Supersedes the prior Sygnum-scoped summary. Different employer/JD entirely (Exeon Analytics — Swiss cybersecurity analytics vendor, NDR/UEBA products, remote-first Switzerland/Germany).

## Final verdict
**Conditional advance to one 60-minute technical screen** (gated on a 15-minute interviewer pre-read of the candidate's portfolio), scoped explicitly as **Senior AI Engineer (IC)** — not the JD's "lead AI initiatives / define best practices / mentor" framing.
- Confidence in advancing to one screen: **0.7**
- Confidence he clears a senior-with-leadership bar: **0.25**

**Open policy question the pipeline can't resolve on its own:** does the JD's "5+ years of experience in software or ML engineering, with a strong focus on NLP, LLMs, or applied AI" mean 5+ years engineering *plus* a current AI focus (lenient — he passes), or 5+ years of AI-focused work specifically (strict — his ~13-month AI record is a 4x shortfall and fails outright)? The hiring manager needs to answer this before spending interview time.

## Pipeline trail
1. **Triage** — PASS. Bar: 5+ yrs software/ML with LLM/applied-AI focus, hands-on LLM app building, Python + LangChain/LlamaIndex, full ML lifecycle, cybersecurity as a plus.
2. **Gap analysis (opus-agent)** — not disqualifying but unverified: entire AI claim rests on ~13 months of unpaid, self-assessed solo work with no eval harness, no metrics, no third-party validation.
3. **Recommendation (sonnet-agent)** — `hold`, confidence 0.55, `needs_closer_look`.
4. **Calibration (opus-agent)** — `revise`. Kept the core instinct (evaluation-systems evidence is genuinely missing) but found the recommendation's supporting evidence was built on a broken chain.

## What calibration changed
- **Pipeline defect confirmed:** per `recommend-and-calibrate`'s own SKILL.md, the recommendation writer reads only `profile.json` and `gap_analysis.json` — it never reads the CV directly, so it inherited every upstream extraction error without a chance to catch them.
- **Hallucinated field became a claimed strength.** `profile.json` asserts `"primary_language": "Python"`. The CV never says this — Python is one item in a 30-item skills line plus a single 2025 side-project bullet, against 15 years of Java/Oracle. The recommendation turned this into strength #4 ("Python listed as primary language... transition underway"), directly contradicting its own gap analysis, which correctly said Python "never appears in a professional delivery role."
- **"15 years" is unverified and contradicted by the CV's own timeline** — documented roles only start Dec 2016 (~8 years across a 9.7-year span, ~20 months of unexplained gaps, 2010–2016 entirely blank). "Clears the seniority bar decisively" rested on an unchecked self-report.
- **Two gaps were mis-weighted.** Cybersecurity is explicitly "a plus" in the JD; the recommendation treated its absence as material. "No third-party artifacts to corroborate" is false — the CV cites published case studies at feketegabor.com/portfolio; nobody checked.
- **Two real risks were dropped.** (1) Environment mismatch: every role is enterprise banking via consultancies (EPAM/UBS, Fintama/Julius Baer) — zero product-company or scale-up experience, against a JD that explicitly wants both; the recommendation cited this background as a strength instead. (2) The CV claims deep learning, RL, and foundation model fine-tuning with zero supporting bullets — for a role whose job is defining honest evaluation standards, that's a first-order credibility risk, not a formatting nit.
- **Corrections in the candidate's favor:** "Opencode/Openterminal familiarity" was scored as missing, but the JD names those as *example* frameworks — daily Claude Code/Codex use is a direct peer, so this requirement is substantially met. Also uncredited by every stage: Killwangen AG, ~20 min from the Zurich office, EU national on a Swiss B permit — zero relocation/authorization friction for a Switzerland-or-Germany role.

## Red flags
- Entire AI/LLM claim rests on ~13 unverified, self-assessed, unpaid months layered on a 15-year unrelated JVM/Spring Boot career.
- No evidence anywhere of the JD's most-emphasized deliverable: LLM evaluation systems with production monitoring.
- `primary_language: "Python"` in `profile.json` is not supported by the CV and propagated into the recommendation as a strength.
- "15+ years" seniority claim is a self-report; CV's own documented timeline supports ~8 years with unexplained gaps.
- PyTorch/TensorFlow/scikit-learn/fine-tuning/RL/deep-learning claims have zero corroborating experience bullets — a credibility risk for a role defining evaluation/safety standards.
- Zero product-company or scale-up experience — every role is enterprise banking via consultancies, against a JD explicitly wanting a fast-paced product environment.
- No cybersecurity/NDR/UEBA domain experience (JD marks this "a plus," not required — don't over-weight it, but it's real ramp-up time for a role embedded with security analysts).

## Green flags
- 15 years of genuine, deep production engineering (Java/Spring Boot, Kubernetes, CI/CD, Kafka, observability) — real scaffolding for productionizing AI even if not yet applied to it.
- Independent AI work genuinely touches nearly every technology the JD names: RAG, MCP, multi-agent orchestration, LangChain/LangGraph.
- Published case-study artifacts at feketegabor.com/portfolio — actual third-party-visible evidence that should be reviewed before the screen, not dismissed as absent.
- Daily Claude Code/Codex use is a direct match for the JD's named "Opencode/Openterminal or similar" requirement.
- Zero work-authorization or relocation friction: Killwangen AG, Swiss B permit, ~20 min from Zurich, for a Switzerland-or-Germany remote-first role.
- AWS Certified Solutions Architect; strong ML-adjacent production-ops track record.

## Recommended technical screen (60 min, after a 15-min interviewer portfolio pre-read)
1. Have the interviewer actually read the feketegabor.com/portfolio case studies before the screen — that's the cheapest available primary evidence on the eval-harness question and nobody in the pipeline used it.
2. Walk through a specific eval harness built, its metrics, and retrieval-quality numbers from the independent RAG/agent work.
3. A concrete production failure diagnosed and fixed in a running LLM system — forces evidence beyond self-assessment.
4. Direct check on the deep-learning/RL/fine-tuning/PyTorch/TensorFlow claims — do they survive a specific technical question, given zero supporting experience bullets.
5. Explicitly scope the conversation as IC-level fit first; only extend into the "lead/define/mentor" framing if (2)–(4) hold up.

**If the deep dive comes back empty on evaluation/monitoring specifics, the realistic fit is mid-level AI engineer or platform/integration hire — not Senior AI Engineer leading NDR/UEBA AI initiatives.**

## Process notes
- The CV's contact details match this PAI instance's own principal identity — this run is a self-assessment of the operator's own application, not an arms-length hiring review.
- **Bug fixed this run:** `results/interview_brief.md` had leaked `</content>`/`</invoke>` tags from a malformed tool call — removed.
- **Bug corrected at invocation time (again):** `recommend-and-calibrate`'s interview-brief subagent is still hardcoded in SKILL.md to a "distributed-systems tools" framing; corrected manually for this run, not yet fixed in the file itself.
- **Structural pipeline defect confirmed by calibration:** the recommendation writer never reads the CV directly — only `profile.json`/`gap_analysis.json` — so it has no way to catch upstream extraction errors (like the unsupported `primary_language: "Python"` field). Worth having the recommendation step read the CV directly, not just derived JSON.
- This run also changed `analyze-gaps` to spawn `opus-agent` instead of `sonnet-agent`; the agent itself flagged persona/framing mismatch mid-task (its fixed calibration-reviewer persona vs. a plain gap-analysis task) — worth checking whether that model choice was intentional.

## Files
- `screening/profile.json`, `screening/triage.json`, `screening/gap_analysis.{md,json}`
- `results/recommendation.json`, `results/interview_brief.md`, `results/calibration.json`, `results/summary.md` (this file)
