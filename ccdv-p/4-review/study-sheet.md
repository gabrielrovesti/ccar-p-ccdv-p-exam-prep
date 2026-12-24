# CCDV-P study sheet

One page per idea: what each blueprint skill asks for, and the usual trap. Generated with Claude.

## Decision rules

| Situation | Usual answer |
| --- | --- |
| Security exploit path | Deterministic control outside the model |
| Mixed failures in one retry path | Classify first, then handle each class |
| New judge, AI reviewer or model | Calibrate or shadow before giving it authority |
| Incident in progress | Mitigate and roll back, then find the cause |
| After the incident | Regression eval plus a monitor |
| Agent failure | Locate the origin: model, harness, tool or data |
| Wrong grounded answer | Diagnose by retrieval stage |
| Interrupted long run | Checkpoint plus idempotency key |
| Slow chat | Streaming and prompt caching |
| Slow pipeline | Parallel tools and fewer turns |
| High cost | Caching, batch, effort, then routing |
| Fixed path in 95% of traces | Move it to a workflow |

## Responses and errors

| Signal | What to do |
| --- | --- |
| `tool_use` | Run the tool and return the result |
| `max_tokens` | Raise the limit or continue. Never resend unchanged |
| `model_context_window_exceeded` | Treat as truncated, then compact or trim |
| `refusal` | Read stop_details, then use a safety path or a permitted fallback model |
| `pause_turn` | Send the content back unchanged to continue |
| `schema_enforcement_failed` | Discard the response and run none of its tool calls |
| 400 | Fix the request. Do not retry |
| 429 with retry-after | Wait, then retry with a cap |
| 429 with no retry-after | May be the monthly spend cap, which retrying cannot fix |
| 529 or 5xx | Back off with jitter, then circuit breaker or fallback |

## Domain 1: Advanced Agent Architecture and Orchestration (17%)

Contracts between agents, state that survives a crash, and context that stays small.

### Multi-Agent Orchestration

- A subagent earns its cost by reading a lot in a clean context and returning a little. Ask for a structured finding, not a transcript.
- Give each worker a complete brief: goal, constraints, output format, and what not to do. A lost constraint is a delegation fault, not a model fault.
- Return an explicit status (ok, empty, failed, partial). Without it the supervisor reads a timeout as “nothing found”.
- Settle shared facts in the supervisor before dispatch, then check the joined result against them.
- Put approval gates on irreversible or costly actions and enforce them in the harness. Gating every read creates approval fatigue.

**Trap:** Adding agents or a bigger model when the brief or the return contract is what broke.

### Durable Execution and State Management

- Checkpoint after each step: messages, tool results, plan, step counter, model ID and prompt version.
- A checkpoint alone cannot close the gap between a side effect and its record. Save an operation ID first and send it as an idempotency key.
- Journal intent, act, then journal the result. On resume, check any started but unconfirmed action before repeating it.
- After a model change, decide explicitly whether to continue, re-plan or restart. Thinking blocks do not carry over freely between models.

**Trap:** “Checkpoint more often” or “ask the model whether it already did it” as the fix for duplicated side effects.

### Architecture Selection at Scale

- Let traces decide. If about 95% of runs take the same path, move that path into a coded workflow and keep the agent for the exceptions.
- If a workflow fails on a long tail of varied inputs, add routing or one bounded agentic step for that tail only.
- Compare cost per completed task and success rate, not cost per call.
- Choose a harness on control needed, data and compliance rules, tracing hooks, and feature support on your platform.

**Trap:** Moving the whole system to one pattern when the data supports a hybrid.

### Context and Memory Architecture

- Large tool outputs needed only briefly: context editing, which clears old tool results.
- Long history whose decisions matter: compaction that keeps decisions, open tasks and identifiers.
- Facts needed in later sessions: persistent memory, with provenance and review.
- Huge tool catalog: tool search with deferred loading.
- New instruction mid-conversation: append a system message to messages. Editing the top-level system prompt invalidates the cached prefix.

**Trap:** A larger context window as the answer to a lossy summary or unbounded tool output.

## Domain 2: Production Integration, Reliability, and Knowledge Grounding (20%)

Classify the failure, find the binding limit, and fix retrieval at the stage that broke.

### Reliability Engineering for Claude Services

- 429 with retry-after: wait that long, then retry with jitter and a cap. 529 and 5xx: back off, then open a circuit breaker if it lasts.
- 400: fix the request. Retrying repeats the error.
- max_tokens, refusal and model_context_window_exceeded all arrive as HTTP 200. Check stop_reason before you read the content.
- Keep 429 pacing separate from the breaker. Throttling is not an outage.
- Test every fallback path with real requests. Platforms differ in features, and caches do not move between models.

**Trap:** One retry path for every failure. This is the official guide’s own sample question.

### Scale and Throughput Management

- Name the binding limit first: requests (RPM), uncached input (ITPM), output (OTPM), or simply cost.
- Cache reads do not count toward ITPM. Uncached input and cache writes do.
- Work that can wait goes to Message Batches: 50% off, separate limits, most finish within an hour, unfinished requests expire at 24 hours.
- Noisy neighbor: per-tenant quotas, separate queues and weighted fair scheduling at your gateway.
- Under overload, apply backpressure early: bound the queue, prioritize, and reject with retry-after.

**Trap:** Raising the global limit when one tenant is starving the rest.

### Production MCP and Change Management

- Tool names, schemas and descriptions are a contract. Version them, support both shapes for a deprecation window, and run evals on the change.
- Remote servers use Streamable HTTP with OAuth. A gateway centralizes auth, allowlists, limits and audit.
- Release in order: offline gate, shadow, canary with automatic rollback, full rollout.
- Change one thing at a time. A prompt edit bundled with a model upgrade cannot be attributed.
- On a model migration, re-baseline token counts and test known breaking changes first.

**Trap:** Treating a tool description edit as harmless because no code changed.

### Retrieval and Knowledge Grounding at Scale

- Diagnose by stage: is it indexed, is it in the top k (recall@k), is it ranked high (precision@k), is it used faithfully (groundedness)?
- Good recall@50 with poor answers points to ranking or generation. Add a reranker before you re-embed.
- Exact identifiers such as error codes and SKUs need keyword search. Hybrid search is the usual default.
- Classic RAG suits fast, predictable lookups. Agentic search suits multi-hop questions and costs more.
- Verify citations, and let the model say that the sources do not cover the question.

**Trap:** Re-embedding the corpus, or editing the prompt, when a stale page is still in the index.

## Domain 3: Observability and Production Monitoring (12%)

Record enough to replay a failure, alert on what users feel, and look at groups rather than single traces.

### Telemetry and Instrumentation

- One trace per task, with spans for each model call, tool call and subagent, and context passed through MCP servers.
- On model calls record model, prompt version, stop_reason, the four token counts, first-token and total latency, retries and request ID.
- input_tokens covers only what follows the last cache breakpoint. Log cache reads and writes separately.
- Under zero data retention, capture metadata only. Encrypted or truncated content is still content.

**Trap:** Turning tracing off entirely for a regulated tenant.

### Production Monitoring and Alerting

- Availability and latency can be green while answers get worse. Add a quality SLI such as sampled task success or groundedness.
- Alert on error-budget burn over several windows, not on single spikes.
- After a model or prompt change, compare distributions by cohort: length, tool calls, refusals, cost, judge score.
- Mark every release on the charts.

**Trap:** More latency or CPU alerts as the answer to rising escalations.

### Trace Analysis at Scale

- Tail-based sampling keeps every error, slow run and expensive run, plus a uniform random sample for unbiased rates.
- Group all traces, failed and successful, by recorded attributes, then compare failure rates between cohorts.
- Report findings as share of failures, share of cost and tenants affected.

**Trap:** Reading more individual traces when the first fifty showed no pattern.

## Domain 4: Advanced Debugging and Incident Response (10%)

Find the first hand-off that went wrong. In an incident, make it stop before you explain it.

### Complex Failure Diagnosis

- Walk the trace: what the model received, what it emitted, what the harness ran, what came back. The first divergence is the origin.
- Origins are model, harness, tool or data. A harness that turns a detailed error into “Tool Error” is a harness fault.
- Measure intermittent failures: replay the same input many times and compare failing runs with passing ones.
- In multi-agent runs, read the brief and the return value before blaming a worker.
- Refusals are their own class. Track the rate by cohort and by stop_details category.

**Trap:** Closing a 1-in-20 bug after a single clean replay.

### Incident Response and Learning Loops

- Mitigate with the fastest safe, reversible step: roll back, flip a flag, disable a tool, or fail over.
- For a security incident, contain first: revoke credentials and disable the path, then scope the damage from audit logs.
- Preserve traces, versions and the timeline before you redeploy.
- Close the loop with a blameless postmortem, a regression eval built from the failing cases, a monitor that would have caught it, and owned actions.

**Trap:** Root-causing for hours while users are affected, or a postmortem that adds no eval and no alert.

## Domain 5: Evaluation Engineering and Quality Assurance (12%)

A gate is only as good as its cases, and a judge is only as good as its agreement with people.

### Evaluation System Design

- Use deterministic checks wherever code can express the rule. Save judges for open-ended quality.
- For agents, grade the end state and the path, over several trials.
- Set release criteria before you see results, and compare with a fresh baseline run on the same cases.
- Contamination: scores rise, quality does not. Saturation: everything scores 98 to 100%. Coverage gap: failures come from cases you never test.
- Block on a slice regression even when the average improves. Test over-refusal as well as harmful requests.

**Trap:** Lowering the threshold, or adding more of the same easy cases.

### LLM-as-Judge Engineering

- Check that human raters agree with each other first. If they do not, fix the rubric.
- Then measure judge agreement with human labels, for example Cohen’s kappa, and confirm on a held-out split.
- Position bias: randomize or run both orders and count only consistent verdicts.
- Withhold gating authority until agreement is acceptable. Recalibrate when the judge model, rubric or task changes.

**Trap:** Treating a consistent judge, or a larger judge, as a correct one.

### Online Quality Measurement

- Match the metric to the task. Extraction: field-level accuracy. Agentic: end-state success. Retrieval: groundedness and citation accuracy. Generation: rubric or preference.
- Randomize A/B tests by user or session, fix the metric and sample size in advance, and watch guardrail metrics.
- Feedback is biased but continuous. Combine it with random sampling.
- Corrections people already make, such as edited fields, are free labels.

**Trap:** A helpfulness score for a structured extraction task.

## Domain 6: Cost and Latency Optimization at Scale (8%)

Take the free wins first, and know which latency you are fixing.

### Cost Architecture at Scale

- Order of levers: caching, input and output hygiene, batch, effort, then model routing.
- Judge cost per completed task, including retries and human fixes.
- Before building a cascade, try one capable model at lower effort. Caches are per model, so routing splits them.
- Zero cache reads across repeated calls means the prefix changes: a timestamp, reordered tools, or a prefix below the minimum length.
- Enforce tenant budgets at the gateway with alerts, then throttling.

**Trap:** Choosing the lowest token price and ignoring extra turns.

### Latency Engineering

- Time to first token: stream, cache the long prefix, lower effort, shorten the input.
- Total latency: fewer sequential turns, parallel tool calls, shorter output, lower effort.
- Return all parallel tool results in one user message.
- Read the profile before choosing. The lever must act on the span where the time goes.

**Trap:** Streaming as the fix for a 12-step pipeline’s total time.

## Domain 7: Runtime Guardrails and Production Security (11%)

The model is not a security boundary. The control that counts sits outside it.

### Runtime Guardrail Systems

- Layer input checks, prompt, tool hooks, sandbox, output checks, human approval and monitoring.
- For irreversible actions, enforce in code: allowlists, approval gates, scoped credentials.
- Sandboxes get no production credentials and only allowlisted egress.
- Tune on labeled benign and malicious cases. Be strict on irreversible actions and lighter, with logging, on reads.

**Trap:** A stronger prompt, lower effort, or logging as the fix for an exploit path.

### Threat Defense and Adversarial Testing for Agentic Systems

- High-risk combination: private data, untrusted input and external communication. Break at least one leg deterministically.
- Tool poisoning: approve a reviewed, pinned version and re-review definitions on update.
- Memory poisoning: tag provenance, gate writes that come from untrusted content, and keep the egress allowlist.
- Red-team by path, automate the cases in CI, and re-run them on every model, prompt or tool change.
- Know the names: OWASP Top 10 for LLM Applications; NIST AI RMF (Govern, Map, Measure, Manage) and its Generative AI Profile.

**Trap:** Telling the agent to ignore embedded instructions and calling it closed.

### Identity, Secrets, and Audit at Scale

- Give each agent its own identity. Shared keys cannot be scoped, rotated or audited per agent.
- Workload identity federation swaps static API keys for short-lived tokens from your own identity provider.
- Pass the signed-in user’s identity to the tool server, so the server scopes the data and the model cannot widen it.
- Keep secrets out of prompts, tool descriptions and logs. The tool or gateway holds the credential.
- Audit logs are append-only and record who, what, when, on whose behalf, and the trace ID.

**Trap:** Putting the customer ID in the prompt and trusting the model to filter by it.

## Domain 8: Agent Fleet Operations for Software Delivery (10%)

Isolate the work, verify more than you generate, and bound anything that runs unattended.

### Parallel Agent Orchestration for Engineering Work

- One worktree and branch per agent.
- Split along module boundaries into independent, verifiable, similar-sized tasks.
- Serialize shared hotspots such as lockfiles, route tables and generated code, or give them one owner.
- Merge foundations first, and re-run tests after each merge.
- Many agents failing the same way points to a shared cause: a broken main branch, the environment, or a common instruction.

**Trap:** Telling agents in CLAUDE.md to stay out of each other’s files in one checkout.

### Verification and AI Code Review Operations

- Introduce AI review in shadow mode: it comments, but it does not block.
- Calibrate precision and recall by category against human review and escaped defects, then gate only the categories that earned it.
- Verify with tests, builds and static analysis. Watch for agents weakening tests.
- Aim human review at risk: auth, payments, migrations, infrastructure.

**Trap:** Letting an uncalibrated reviewer block merges on day one.

### Unattended and Event-Driven Agent Operations

- Every unattended run needs a budget, a stop condition, checkpoints, notification and an escalation rule.
- Deduplicate events, so one CI failure firing 20 times starts one agent.
- Least privilege: open pull requests, no pushes to main, no production credentials.
- A first responder gathers evidence and proposes a fix. A person approves the risky step.

**Trap:** More hours or more agents instead of a stop condition.

### Organization-Wide Coding Agent Configuration

- Managed settings sit above command line, local, project and user settings.
- Permission rules run deny, then ask, then allow, across all scopes. An allow never carves an exception out of a deny.
- Allowlist MCP servers centrally, export telemetry, and route through a gateway.
- Shared prompts, Skills and MCP servers need an owner, versioning, evals and a security review.

**Trap:** Putting organization policy in user or project settings, where developers can change it.
