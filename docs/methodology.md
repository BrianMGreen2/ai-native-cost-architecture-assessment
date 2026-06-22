# Methodology & Technical Appendix

## AI-Native Cost Architecture Self-Assessment

**Version:** 1.0  
**Last Updated:** January 2026  
**Purpose:** Detailed methodology for the AI-Native Cost Architecture Self-Assessment, including scoring logic, maturity tiers, archetype framework, scenario planning, benchmarking approach, recommendation library, validation status, and privacy/data handling.

---

## 1. Assessment Purpose

The AI-Native Cost Architecture Self-Assessment helps founders, builders, venture studios, startup advisors, and early-stage investors evaluate whether an AI-native product or workflow is designed for sustainable cost, scalable unit economics, and governable agentic behavior.

The assessment is built around a core principle:

> In AI-native companies, architecture is unit economics. Governance is margin protection.

The assessment does not evaluate whether a startup has a good idea, strong market opportunity, or compelling demo. Instead, it evaluates whether one specific AI workflow has enough cost visibility, architectural discipline, and governance controls to scale responsibly.

---

## 2. Unit of Assessment

The assessment should be completed for **one AI workflow, product feature, or agentic use case** at a time.

Examples include:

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
- Multi-step agentic task workflow

The assessment is not intended to score an entire company in one pass. A startup may have multiple AI workflows with different cost profiles, risk profiles, and maturity levels.

---

## 3. Cost Architecture Scoring Methodology

The assessment evaluates one AI workflow across ten dimensions.

| Dimension | Weight | Range | Purpose |
|---|---:|---:|---|
| Workflow Cost Visibility | 12% | 0–3 | Measures whether the team knows which workflows or actions drive compute cost |
| Premium Model Justification | 10% | 0–3 | Evaluates whether expensive models are used only where complexity, risk, or value justify them |
| Smaller Model Opportunities | 10% | 0–3 | Evaluates whether tasks can be routed to smaller, cheaper, local, or specialized models |
| Prompt & Context Caching | 10% | 0–3 | Measures whether reusable prompts, schemas, instructions, or repeated context are identified and cached |
| API vs Runtime Inference | 10% | 0–3 | Evaluates whether source-of-truth data is retrieved rather than inferred unnecessarily |
| Retrieval & RAG Discipline | 10% | 0–3 | Measures whether retrieval, chunking, source authority, and context size are managed intentionally |
| Deterministic Workflow Steps | 8% | 0–3 | Evaluates whether rules, templates, or structured logic are used where generative inference is unnecessary |
| Agent Runtime Limits | 12% | 0–3 | Measures whether loops, tool calls, retries, token use, and autonomy are bounded |
| Human Review & Escalation | 8% | 0–3 | Evaluates whether human oversight is targeted to risk, uncertainty, or business impact |
| Cost per Completed Task | 10% | 0–3 | Measures whether the team understands unit cost today and how it changes with scale |

**Total Raw Score Range:** 0–30 points  
**Weighted Score Range:** 0–100%

---

## 4. Response Scale

Each dimension is scored using a 0–3 maturity scale.

| Score | Label | Description |
|---:|---|---|
| 0 | Not defined | The team has not addressed this dimension or does not know the answer. |
| 1 | Informal / ad hoc | The team has discussed the issue or handled it manually, but no clear design, metric, or ownership exists. |
| 2 | Partially designed | The team has some architectural decisions, controls, routing logic, cost tracking, or workflow rules in place, but implementation is incomplete or inconsistently measured. |
| 3 | Designed, measured, and governed | The dimension is explicitly designed into the workflow, measured with telemetry or review processes, assigned to an owner, and reviewed over time. |

---

## 5. Scoring Rationale

The dimensions are designed to assess whether the startup can answer the AI-native version of unit economics diligence:

- What does one completed AI workflow cost?
- Which parts of the workflow require expensive reasoning?
- Which parts can be cached, routed, retrieved, automated, or handled deterministically?
- What prevents agentic behavior from creating runaway cost?
- How does cost change as usage grows?
- Can the team explain its architecture as part of its business model?

The highest emphasis is placed on workflow cost visibility, agent runtime limits, and cost per completed task because these dimensions most directly affect sustainable scaling, margin protection, and investor diligence.

---

## 6. Maturity Tier Classification

Assessment results are grouped into four maturity tiers.

| Tier | Weighted Score | Label |
|---|---:|---|
| Tier 1 | 0–25% | Demo-Driven Architecture |
| Tier 2 | 26–50% | Emerging Cost Awareness |
| Tier 3 | 51–75% | Cost-Aware Builder |
| Tier 4 | 76–100% | Investor-Ready Cost Architecture |

See `docs/scoring-framework.md` for full tier definitions.

---

## 7. Archetype Classification

The assessment assigns a primary cost-architecture archetype based on total score, dimension scores, and dominant gaps.

The six archetypes are:

1. The Impressive Demo
2. The Model-Heavy Builder
3. The Context Bloater
4. The Agentic Over-Orchestrator
5. The Cost-Aware Operator
6. The Architecture-as-Moat Startup

See `docs/archetypes.md` and `assessment/archetype-rules.json`.

---

## 8. Scenario Planning

Scenario planning helps founders and investors understand how a workflow’s cost architecture may change as the company scales.

Potential scenarios include:

- Usage Scales 10x
- Premium Model Dependence Persists
- Agentic Complexity Increases
- Retrieval Volume Expands
- Enterprise Buyer Diligence

See `docs/scenario-planning.md`.

---

## 9. Recommendation Library

Recommendations are generated from:

- Lowest-scoring dimensions
- Primary archetype
- Secondary archetype
- Workflow maturity tier
- Presence of agentic behavior
- Presence of retrieval/RAG
- Presence of premium model usage
- Known or suspected scale pressure

See `assessment/recommendations.json` and `assessment/workshop-paths.json`.

---

## 10. Benchmarking Approach

Early versions of this assessment should treat benchmarking as directional and limited.

Initial reports may include:

- Research-based generalizations
- Qualitative comparisons
- Aggregate maturity patterns from workshop cohorts
- Clear disclaimers that benchmarks are not yet system-validated

Future benchmarking should only use anonymized, aggregated data with minimum sample thresholds.

---

## 11. Validation Status

**Version 1.0 — Initial Methodology**

This framework is designed for practical use in workshops, founder diagnostics, and early online assessment pilots.

It is not yet empirically validated against large-scale production outcome data.

Planned validation sources include:

- Workshop participant feedback
- Assessment completion data
- Archetype match-rate review
- Follow-up surveys on recommendation usefulness
- Comparison of self-assessment scores with implementation evidence
- Investor and founder feedback

---

## 12. Disclaimer

This assessment is provided for educational and strategic planning purposes.

It does not constitute legal, financial, investment, accounting, cybersecurity, or technical architecture advice.

Users should consult qualified professionals for guidance specific to their company, jurisdiction, technical environment, funding strategy, and customer commitments.
