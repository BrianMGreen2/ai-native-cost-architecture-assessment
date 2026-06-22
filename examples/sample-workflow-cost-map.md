# Sample Workflow Cost Map

## Workflow name

AI research assistant for startup market scans

## User action

Founder asks the agent to research competitors and produce a market summary.

## Completed task / value event

A structured market scan with competitor list, positioning summary, and recommended follow-up questions.

---

## Workflow steps

| Step | Description | Cost driver | AI needed? | Alternative |
|---:|---|---|---|---|
| 1 | Classify the research request | Model call | Yes | Smaller model |
| 2 | Search web or database | API/tool call | No | Search API |
| 3 | Retrieve relevant documents | Retrieval/RAG | Yes | Retrieval limits |
| 4 | Summarize findings | Model call | Yes | Premium model only for synthesis |
| 5 | Validate sources | Tool/model | Partial | Deterministic source checks |
| 6 | Generate final report | Model call | Yes | Cached template |
| 7 | Store memory | Storage | Maybe | Store only durable preference/context |

---

## Cost control opportunities

- Use smaller model for intent classification.
- Cache the report structure and system instructions.
- Limit retrieval to top relevant sources.
- Set maximum tool calls.
- Use premium model only for synthesis.
- Add stop condition if sources are insufficient.

---

## Next action

Define agent runtime budget and track cost per completed market scan.
