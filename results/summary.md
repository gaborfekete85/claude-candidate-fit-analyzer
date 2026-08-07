# Screening Summary — Gabor Fekete → Sygnum Bank, Senior Software Engineer (AI Hub)

> Rerun after the CV was updated to add an "AI Engineer — Independent Projects" role (Jul 2025–present) covering LLM APIs, TypeScript, RAG, MCP, multi-agent orchestration, and daily Claude Code/Codex use. This supersedes the prior run's summary, which was based on an earlier CV version that failed triage.

## Final verdict
**Hire (advance) — but with confidence downgraded from 0.68 to ~0.55, and the next step downgraded from a system-design panel to a technical screen.**
**Next step:** a depth-verification technical screen on TypeScript and RAG internals *before* committing a system-design panel — if that depth isn't there, the panel is wasted.

## Pipeline trail
1. **Triage** — PASS. The updated CV's independent-projects entry closes the previous run's core gaps (TypeScript, MCP, RAG, agent orchestration, Claude Code/Codex).
2. **Gap analysis** — no foundational gaps remain; residual gaps are second-order: no Azure, no named vector store/hybrid-search/eval-metrics depth in the RAG work, and the AI/LLM track (~13 months) hasn't yet overlapped with the regulated-banking track (pre-AI-pivot). Not disqualifying — assessed as a closeable maturity gap.
3. **Recommendation (sonnet-agent)** — `hire`, confidence 0.68, `proceed_to_system_design`.
4. **Calibration (opus-agent)** — `revise`. Kept the "advance" call but rejected the supporting evidence and downgraded confidence and next-stage.

## What calibration changed
- **Inverted TypeScript assessment (the most consequential error).** The recommendation listed "Strong TypeScript + Java + Python combination" as a strength. TypeScript actually appears exactly once in the whole CV, in a single Independent Projects bullet, and is absent from Core Skills (which lists Python instead). ~13 months of self-directed, unverifiable work is not a strength for the role's stated primary production language — it's the single biggest gap, more consequential than the Azure gap the recommendation led with (Azure is a learnable platform delta for someone AWS-certified; primary-language depth isn't something a senior hire ramps into).
- **Factually wrong gap.** The recommendation claimed "No React or other frontend framework experience mentioned." The CV's Core Skills line explicitly ends with "Frontend – React / React Native." The defensible criticism is the opposite: React is an unevidenced keyword, not an absent one. This is the same `key_skills`-dropping extraction bug flagged in the prior run, still recurring.
- **Banking tenure inflated.** Recommendation claimed "5+ years" regulated banking; actual is 4.0 years (Julius Baer 3y1m + UBS 11m). Inherited from `gap_analysis.json`, which separately overstated "15+ years in banking/finance" by conflating total career length with banking-specific tenure.
- **Unassessed domain mismatch.** Sygnum is a digital-asset bank with a self-described "crypto-native team," and the JD closes on blockchain passion. The CV has zero blockchain/crypto/digital-asset content — neither the gap analysis nor the recommendation ever flagged this.
- **Root cause identified: evidence laundering.** The CV's self-declared "Core Skills" keyword list was extracted into `profile.json`'s `key_skills` and then cited downstream as demonstrated competency. Deep Learning, Reinforcement Learning, PyTorch, TensorFlow, scikit-learn, and Foundation Model Fine-Tuning all appear as claimed skills with zero corresponding experience bullets anywhere in the CV. No upstream stage flagged that asymmetry before it became confidence.

## Red flags
- TypeScript strength claim is inverted — actual evidence is thin and unverifiable (~13 months, self-directed, no employer/third-party validation).
- React gap claim is factually false (same recurring extraction bug as the prior run).
- Banking tenure inflated (~5 yrs claimed vs. 4.0 yrs actual; a separate upstream claim of "15+ years in banking" overstated by ~11 years).
- Sygnum's crypto-native/digital-asset domain fit is entirely unassessed — CV has zero blockchain/crypto content.
- Nearly all AI/LLM evidence sits in ~13 months of unemployed, self-attested independent work (`open_source_contributions: false`) with no third-party validation.
- "15+ years" seniority baseline is unverified against documented employment (starts Dec 2016); undocumented periods 2010–2016, Nov 2019–Nov 2020, Oct 2021–Jun 2022.
- Credential softness: JHU Agentic AI is in-progress; "Professional Certificate in AI & Machine Learning" names no issuer; AWS SAA has no shown issue date (lapses after 3 years).
- Mild tension: JD wants someone who avoids "defaulting to a framework," while the candidate's only formal agent credential is LangChain/LangGraph Academy — worth probing, not disqualifying.
- **Process:** the candidate is the operator of the system running this evaluation. This is a self-screen and must not be represented as an independent third-party assessment.

## Green flags
- Explicit daily hands-on use of Claude Code and Codex — a named JD requirement most senior candidates won't have.
- Genuine MCP server-building experience — an explicit JD stand-out differentiator.
- 15 years of deep, employer-verified Java/Spring Boot engineering with TDD discipline (JUnit, Mockito, Testcontainers) and full lifecycle ownership.
- Four years inside Swiss/US regulated banks (Julius Baer, UBS), including Technical Excellence group membership and high-risk POC work — real regulated-industry credibility, correctly counted at 4 years, not 5+.
- Strong systems/ops substrate matching the JD's "think in systems" emphasis: microservices, Kubernetes, containerization, CI/CD, Kafka, observability (Grafana, Kibana, Datadog).
- AWS Certified Solutions Architect — makes the Azure gap a learnable platform delta rather than a structural weakness.
- Current, specific LLM-engineering depth (model routing across tiers, structured extraction, streaming, extended thinking) suggesting real engagement, not just surface familiarity.
- Zurich-corridor local with a Swiss B permit — no relocation/work-authorization friction.
- Structural insight carried forward from the recommendation: regulated-banking discipline and hands-on LLM engineering both exist in this candidate's history but have never overlapped — the right thing to probe, not a disqualifier.

## Recommended technical screen (45 min) — resolve before any system-design round
1. Walk through the architecture of the independent AI project(s) end-to-end: vector store choice, chunking/embedding strategy, evaluation/retrieval metrics, and specific agent design patterns used (ReAct, routing, planning) — verify depth vs. keyword familiarity.
2. Live TypeScript coding segment building a small agent against an LLM API, since this is the JD's stated primary production language and the CV's weakest verified area.
3. How compliance/audit-trail/access-control discipline from the banking years would transfer to LLM/agent systems, given the two tracks have never overlapped.
4. Direct check on the "15+ years" and banking-tenure framing, and on the fine-tuning/deep learning/RL/PyTorch/TensorFlow claims that have no corresponding experience bullets.

**If TypeScript/RAG depth doesn't hold up under (1)–(2), reconsider before a system-design panel. If it does, this becomes a stronger hire than 0.55 confidence suggests.**

## Process notes
- The CV's contact details match this PAI instance's own principal identity — this run is a self-assessment of the operator's own application, not an arms-length hiring review. Read the output as application-fit guidance, not an independent verdict.
- **Recurring pipeline defect:** `screening/profile.json`'s `key_skills` extraction has now dropped React/React Native from the CV in every run so far, despite it being explicitly listed. This directly caused a factually wrong gap in this run's recommendation. Worth fixing the `haiku-agent` extraction prompt if the pipeline continues to be used.
- Two skill-file bugs found and fixed at invocation time in earlier runs: `extract-screen`'s hardcoded Java-only minimum bar (fixed in SKILL.md), and `recommend-and-calibrate`'s interview-brief step hardcoded to a "distributed-systems tools" framing (corrected again this run, not yet fixed in SKILL.md).
- `.claude/CLAUDE.md` still describes the sample input as a "TWINT Senior Software Engineer JD" while `data/raw/job_description.txt` is the Sygnum JD — still unaddressed.

## Files
- `screening/profile.json`, `screening/triage.json`, `screening/gap_analysis.{md,json}`
- `results/recommendation.json`, `results/interview_brief.md`, `results/calibration.json`, `results/summary.md` (this file)
