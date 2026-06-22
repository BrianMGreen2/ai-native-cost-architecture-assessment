# Scoring Framework

## Overview

The AI-Native Cost Architecture Self-Assessment evaluates a single AI workflow across ten dimensions. Each dimension receives a score from 0 to 3 and a predefined weight.

The raw score ranges from 0 to 30. The weighted score ranges from 0 to 100%.

---

## Dimensions

| ID | Dimension | Weight |
|---|---|---:|
| workflow_cost_visibility | Workflow Cost Visibility | 0.12 |
| premium_model_justification | Premium Model Justification | 0.10 |
| smaller_model_opportunities | Smaller Model Opportunities | 0.10 |
| prompt_context_caching | Prompt & Context Caching | 0.10 |
| api_vs_runtime_inference | API vs Runtime Inference | 0.10 |
| retrieval_rag_discipline | Retrieval & RAG Discipline | 0.10 |
| deterministic_workflow_steps | Deterministic Workflow Steps | 0.08 |
| agent_runtime_limits | Agent Runtime Limits | 0.12 |
| human_review_escalation | Human Review & Escalation | 0.08 |
| cost_per_completed_task | Cost per Completed Task | 0.10 |

---

## Scoring formula

For each dimension:

```text
dimension_weighted_score = (dimension_score / 3) * dimension_weight
```

Overall weighted score:

```text
overall_weighted_score = sum(dimension_weighted_score) * 100
```

Raw score:

```text
raw_score = sum(dimension_score)
```

---

## Response scale

| Score | Label | Description |
|---:|---|---|
| 0 | Not defined | The team has not addressed this dimension or does not know the answer. |
| 1 | Informal / ad hoc | The team has discussed the issue or handled it manually, but no clear design, metric, or ownership exists. |
| 2 | Partially designed | The team has some architecture, rules, or tracking in place. |
| 3 | Designed, measured, and governed | The system has explicit controls, telemetry, ownership, and review. |

---

## Maturity tiers

| Tier | Weighted score | Label | Summary |
|---|---:|---|---|
| Tier 1 | 0–25% | Demo-Driven Architecture | Compelling workflow, but cost structure is not yet visible. |
| Tier 2 | 26–50% | Emerging Cost Awareness | Cost matters are recognized, but controls remain informal or incomplete. |
| Tier 3 | 51–75% | Cost-Aware Builder | Architecture is becoming intentional, but measurement and governance may be incomplete. |
| Tier 4 | 76–100% | Investor-Ready Cost Architecture | Workflow cost, controls, and scaling implications can be explained credibly. |

---

## Interpretation guidance

This score should not be interpreted as a valuation, investment recommendation, production-readiness certification, or technical architecture audit.

Use the result to identify:

- Dominant cost-architecture gaps
- Near-term improvement opportunities
- Appropriate next workshop or lab
- Investor or buyer diligence questions
- Areas needing deeper technical review
