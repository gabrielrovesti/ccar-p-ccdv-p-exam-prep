# CCDV-P cheat sheet

## Decision rules that answer most questions

| If the question is about… | The answer usually… |
|---|---|
| A security exploit path | adds a **deterministic control outside the model** (allowlist, approval gate, scoped credentials, sandbox). Never "stronger prompt", "lower effort" or "just log it" |
| Mixed failures in a retry path | **classifies** them: backoff for 429/5xx, fix for 400, bigger budget for `max_tokens`, safety path for `refusal` |
| A judge, AI reviewer or new model | **calibrates or shadows first**, then grants authority |
| An outage or regression in progress | **mitigates first** (rollback or flag), then root-causes |
| After an incident | adds a **regression eval + monitoring**, in a blameless postmortem |
| A failure in an agent | **localizes the origin** (model / harness / tool / data) before fixing |
| Cost | caching and hygiene → batch → effort → routing; judge **per completed task** |
| Latency | TTFT → streaming and caching; total → parallel tools, fewer turns, shorter outputs, effort |
| Retrieval quality | **diagnoses by stage**: ingestion → recall@k → ranking → groundedness |
| Long-running agents | checkpoint, idempotency keys, resume; record model and prompt version |
| Context limits | context editing (tool results), compaction (history), memory (cross-session), tool search (catalogs), subagents (reading) |
| Workflow vs agent | follows **production trace data**; fixed paths → workflow |
| Parallel coding agents | **worktrees**, decomposition along module boundaries, serialize hotspots |
| Unattended agents | budgets, dedupe, checkpoint, notify, escalate, least privilege |

## Stop reasons and errors

| | Meaning | Do |
|---|---|---|
| `end_turn` | done | use the output |
| `tool_use` | wants a tool | run it, return `tool_result` (all parallel results in **one** message; errors with `is_error`) |
| `max_tokens` | hit the cap | raise the budget, continue, or ask for less. Don't retry unchanged |
| `pause_turn` | long server-tool turn paused | send it back to continue |
| `refusal` | declined (HTTP 200!), `stop_details.category` | safety path or a permitted fallback model; measure by cohort; never resend to the same model |
| `model_context_window_exceeded` | filled the context window | treat as truncated; compact or trim |
| `schema_enforcement_failed` | output does not match the schema (rare) | discard it; run none of its tool calls |
| 429 | rate limited | backoff and honor `retry-after`; queue; shed load. **No `retry-after`** can mean the monthly spend cap: retrying will not help |
| 529 / 5xx | overloaded or server error | backoff, circuit breaker, fallback |
| 400 | bad request | fix it. No retry |

## Numbers worth knowing (check current docs)

- Cache read: 0.1× on most models, 0.05× on Opus/Sonnet 5.5 and 5.6, 0.025× on Fable 5.1 and 5.2 of the input price; 5-minute cache write ≈ 1.25×; at most 4 breakpoints; minimum cacheable prefix is 512 tokens on current models, more on older ones.
- Batch API ≈ 50% off, results within 24 h.
- Render order for caching: `tools` → `system` → `messages`.
- SDK default retries: 2, on connection errors, 408, 409, 429, 5xx.
- Exam: 70 items / 120 min / pass 720 of 1,000 / 60 scored.

## Frameworks

- **OWASP Top 10 for LLM Apps (2025):** prompt injection · sensitive info disclosure · supply chain · data and model poisoning · improper output handling · excessive agency · system prompt leakage · vector and embedding weaknesses · misinformation · unbounded consumption.
- **NIST AI RMF:** Govern · Map · Measure · Manage, plus the **Generative AI Profile** (NIST AI 600-1).
- **The lethal combination:** private data + untrusted input + external communication. Break one leg.

## Metrics by task type

extraction → field P/R/F1, schema validity · generation → rubric judge, preference · agentic → end-state success, steps and $ per success, forbidden actions · RAG → recall@k, groundedness, citation accuracy, abstention.

## Judge calibration checklist

human IRR first → judge–human kappa → swap order (position bias) → held-out confirm → then gate → re-calibrate on judge model change.
