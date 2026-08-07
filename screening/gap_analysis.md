# Gap Analysis — Exeon Senior AI Engineer vs. Gabor Fekete

Sources: `data/raw/job_description.txt`, `data/raw/candidate_cv.md`

## Top gaps (turn1: Identify skills gaps)

1. **Applied-AI depth against the 5+ year bar.** The JD wants 5+ years focused on NLP/LLMs/applied AI. All fifteen employed years are Java/Java EE, Spring Boot, Oracle, Kafka; LLM work starts July 2025 — roughly 13 months, self-directed, with no employer or client named. For a role that leads AI initiatives and mentors, that is thin.

2. **No evidence of deployed, evaluated LLM systems.** The JD's core deliverables are RAG pipelines plus evaluation systems and production monitoring. The CV says "production-style systems" and "independent projects" — no users, no scale, no latency/cost numbers, no eval harness, no regression or safety testing. Evaluation, the JD's most emphasized responsibility, appears nowhere.

3. **Unsupported ML-stack claims; Python as a second language.** PyTorch, TensorFlow, scikit-learn, fine-tuning, deep learning and RL appear only in the Core Skills line and in coursework certificates — no experience bullet, project or outcome substantiates them. Python likewise appears in skills and 2025 side projects, never in a professional delivery role. Full ML lifecycle experience (training, drift, retraining) is absent; the strong production-ops record belongs to JVM microservices.

## Disqualification check (turn2: Does turn1 disqualifies?)

- **Not disqualifying at the screening stage.** The requirement reads "5+ years of experience in software *or* ML engineering, with a strong focus on..." — 15+ years of engineering clears the years bar, and the RAG / multi-agent / MCP work sitting on top of real Kubernetes, CI/CD and observability depth is genuine scaffolding for productionising AI.
- **But it is not cleared either — it is unverified.** The entire AI claim rests on ~13 months of unpaid, self-assessed solo work with no third-party validation. Advance conditionally into a technical deep dive that forces evidence: a specific eval harness he built and its metrics, retrieval quality numbers, a concrete failure he diagnosed and fixed in a running system.
- **Reject if that deep dive comes back empty.** Exeon needs this hire to define evaluation, safety and responsible-deployment practice for data scientists and security analysts. A builder who has never measured or operated an LLM system in production cannot set that bar; the realistic fit would then be a mid-level AI engineer or a platform/integration hire, not Senior AI Engineer leading NDR and UEBA AI initiatives.

## Missing skills

- Cybersecurity domain experience
- Network detection & response (NDR)
- UEBA behavior analytics
- LLM evaluation systems
- AI safety and responsible deployment
- Production-deployed LLM applications
- Prompt engineering frameworks
- Demonstrated fine-tuning pipelines
- Full ML lifecycle / production model monitoring
- Production Python codebases
- LlamaIndex
- Opencode / Openterminal familiarity
- Scale-up product company environment
