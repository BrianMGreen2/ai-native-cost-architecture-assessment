# AI-Native Cost Architecture Self-Assessment

**In AI-native companies, architecture is unit economics. Governance is margin protection.**

The **AI-Native Cost Architecture Self-Assessment** is a practical diagnostic framework for founders, builders, venture studios, startup advisors, and early-stage investors evaluating whether an AI-native workflow is designed for sustainable cost, scalable unit economics, and governable agentic behavior.

The assessment helps teams evaluate **one AI workflow at a time** across cost visibility, model routing, prompt/context caching, API vs runtime inference decisions, retrieval discipline, deterministic workflow design, agent runtime limits, human review, and cost per completed task.

This repository contains the public methodology, scoring framework, archetype definitions, example report structure, and workshop materials for the **Taming the Cost Beast: AI-Native Startup Edition** series from Agentic Village.

---

## What this assessment is for

Use this framework to evaluate a single AI-enabled workflow, product feature, or agentic use case, such as:

- AI research assistant
- Agentic sales workflow
- Customer support copilot
- Healthcare intake assistant
- Compliance review assistant
- Contract analysis workflow
- AI coaching product
- Internal operations agent
- Coding assistant
- Document summarization pipeline
- RAG-powered knowledge assistant
- Multi-step agentic workflow

The assessment is not intended to score an entire company in one pass. A startup may have multiple AI workflows with different cost profiles, risk profiles, and maturity levels.

---

## Core assessment dimensions

The assessment evaluates one workflow across ten dimensions:

1. Workflow Cost Visibility
2. Premium Model Justification
3. Smaller Model Opportunities
4. Prompt & Context Caching
5. API vs Runtime Inference
6. Retrieval & RAG Discipline
7. Deterministic Workflow Steps
8. Agent Runtime Limits
9. Human Review & Escalation
10. Cost per Completed Task

Each dimension is scored from **0–3**:

| Score | Meaning |
|---:|---|
| 0 | Not defined |
| 1 | Informal / ad hoc |
| 2 | Partially designed |
| 3 | Designed, measured, and governed |

---

## Maturity tiers

Assessment results map to four maturity tiers:

| Tier | Weighted score | Label |
|---|---:|---|
| Tier 1 | 0–25% | Demo-Driven Architecture |
| Tier 2 | 26–50% | Emerging Cost Awareness |
| Tier 3 | 51–75% | Cost-Aware Builder |
| Tier 4 | 76–100% | Investor-Ready Cost Architecture |

---

## Archetypes

The assessment also assigns a cost-architecture archetype:

1. The Impressive Demo
2. The Model-Heavy Builder
3. The Context Bloater
4. The Agentic Over-Orchestrator
5. The Cost-Aware Operator
6. The Architecture-as-Moat Startup

Each archetype is designed to help founders and investors recognize the workflow's dominant cost-architecture pattern and identify the next best tactical improvement path.

---

## Repository contents

```text
docs/
  methodology.md
  scoring-framework.md
  archetypes.md
  scenario-planning.md
  privacy-data-handling.md
  limitations-validation.md
  workshop-guide.md

assessment/
  questions.json
  dimensions.json
  scoring-rules.json
  archetype-rules.json
  recommendations.json
  workshop-paths.json

templates/
  assessment-report-template.md
  investor-summary-template.md
  founder-workflow-map.md
  30-day-action-plan.md

examples/
  example-startup-assessment.json
  example-report.md
  sample-workflow-cost-map.md

tests/
  scoring.test.json
  archetype-classification.test.json

app/
  README.md
  placeholder.md
```

---

## Suggested use

This repo can support:

- In-person founder workshops
- Investor diligence conversations
- Agentic Village online assessments
- Internal product architecture reviews
- AI unit economics discovery sessions
- Early-stage AI governance advisory work

---

## Important limitations

This assessment is a diagnostic and educational framework. It does **not** provide:

- Legal advice
- Investment advice
- Financial audit
- Security audit
- Technical code review
- Compliance certification
- Market validation
- Formal valuation
- Model accuracy benchmarking

Teams should consult qualified legal, financial, technical, security, and investment professionals as needed.

---

## License and reuse

This public methodology is provided for educational and evaluation purposes.

Commercial reuse, derivative assessment products, or redistribution require written permission.

See [LICENSE](LICENSE).

---

## Attribution

Created by **Brian M. Green / Agentic Village**.

Website: [AgenticVillage.net](https://agenticvillage.net)
