# Archetype Framework

## Purpose

The archetype framework translates assessment results into practical patterns founders, builders, and investors can understand.

Each archetype identifies a dominant cost-architecture posture and recommends a practical next step.

---

## Archetype 1: The Impressive Demo

**Pattern:** The product shows well, but the underlying cost structure is not yet understood.

**Common signals:**

- Strong demo experience
- Heavy reliance on premium models
- Limited cost telemetry
- Long prompts or large context windows
- No routing strategy
- No agent runtime limits
- No cost per task estimate

**What this means:** The product may be compelling, but the company has not yet proven that the workflow can scale economically.

**Primary recommendation:** Map one core workflow and estimate cost per completed task.

---

## Archetype 2: The Model-Heavy Builder

**Pattern:** The workflow uses generative AI for too many steps that could be handled by APIs, rules, templates, retrieval, or smaller models.

**Common signals:**

- Premium models used for routine tasks
- Model asked to infer structured facts
- Few deterministic workflow steps
- Limited API-first design
- Weak task-to-model decomposition

**What this means:** The startup may improve margins quickly by decomposing workflows and routing tasks more deliberately.

**Primary recommendation:** Build an API vs Inference Decision Map and Task-to-Model Routing Matrix.

---

## Archetype 3: The Context Bloater

**Pattern:** The workflow uses too much context, retrieves too much information, or repeatedly sends large prompt components.

**Common signals:**

- Long prompts
- Low or no caching
- Repeated policy/instruction blocks
- Large RAG payloads
- Weak chunking strategy
- High token usage per task

**What this means:** The company may be paying for unnecessary context. Better chunking, caching, and prompt modularity can reduce cost and improve reliability.

**Primary recommendation:** Build a Prompt Component & Caching Map and RAG Cost Hygiene Checklist.

---

## Archetype 4: The Agentic Over-Orchestrator

**Pattern:** The product relies on multi-step agents without enough runtime boundaries.

**Common signals:**

- Multiple tool calls per request
- Retry loops
- Unclear stop conditions
- No cost ceiling per run
- No retrieval or tool-call budget
- Unpredictable cost per task

**What this means:** The agent may create value, but autonomy is not yet bounded by cost and risk controls.

**Primary recommendation:** Define an Agent Runtime Budget and escalation policy.

---

## Archetype 5: The Cost-Aware Operator

**Pattern:** The team has begun translating AI architecture into measurable cost controls and governance practices.

**Common signals:**

- Cost per workflow is partially tracked
- Premium models are justified for some tasks
- Some tasks are routed
- Some context is cached
- Retrieval is intentional
- Human review is risk-based
- Scaling assumptions are visible

**What this means:** The company is moving from AI experimentation toward scalable AI operations.

**Primary recommendation:** Strengthen telemetry, evaluation, and investor-ready unit economics.

---

## Archetype 6: The Architecture-as-Moat Startup

**Pattern:** The startup can show how cost-aware architecture improves margins, reliability, defensibility, and investor confidence over time.

**Common signals:**

- Cost per completed task is measured
- Model routing is explicit
- Caching is intentional
- API vs inference decisions are documented
- RAG is source-aware and cost-aware
- Agent runtime budgets are defined
- Human review is targeted
- Architecture supports investor diligence

**What this means:** The startup can explain not only why the product works, but why it can scale.

**Primary recommendation:** Package the architecture story for investors, enterprise buyers, and strategic partners.

---

## Hybrid profiles

Many AI-native workflows will match more than one archetype.

Example: A startup may be both a Context Bloater and an Agentic Over-Orchestrator if it uses repeated long prompts inside multi-step agent loops.

Reports should identify:

- Primary archetype
- Secondary archetype
- Confidence score
- Main cost driver
- Recommended next workshop path
