# CCDV-P read-through

131 short concepts for CCDV-P, in blueprint order. Reading them all takes about 30 minutes. In a hurry, read only the “Choose” lines. There is also a [web page version](./read-through.html) to download and open in a browser. Generated with Claude.

## Twelve rules that settle most questions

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

## Domain 1: Advanced Agent Architecture and Orchestration (17%)

### Context and Memory Architecture

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Save the facts, then let context shrink** | Compaction or clearing drops exact figures, citations or rejected options that are needed later. | Write each fact to a memory file or evidence store when it is first read, and produce the final output from that store. Leave clearing or compaction on. | Turning compaction off, or asking for “better summaries”. Exact values belong in a record, not in a summary. |
| **Compaction for long conversations** | Old turns pile up, but the thread of decisions still matters. | Enable compaction with a trigger below the context limit. Fixed rules go in the system prompt, because compaction replaces only the conversation turns. | Dropping all turns older than N. The scope and the decisions go with them. |
| **Memory across sessions** | Preferences or facts must survive into the next session, or old notes contradict new ones. | Keep a persistent store separate from the chat. Each person or fact gets its own entry with source and date. Updates rewrite the entry and mark the old value as superseded. | Wiping memory every week, or loading every file and letting the model choose. |
| **Too many tools** | 90 or more tools must stay available, but their definitions fill the context. | Add the tool search tool and mark most definitions with defer_loading. Load only the handful used all the time. | Removing or capping tools when the scenario says that all must stay. |
| **Change the rules mid-conversation without losing the cache** | A new instruction or restriction is needed in a live session, and cache reads fall to zero. | Add the new rule as a system message at the end of messages. Keep the tool list fixed, and let the tool’s handler refuse what is not allowed right now. | Editing the top-level system prompt or removing a tool. Both change the cached prefix. |

### Multi-Agent Orchestration

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Structured handoffs** | Agents pass whole transcripts, ask twice, or a bad result slips into the merge. | Return a fixed record: finding, confidence, open questions and links to the evidence. Validate it at the handoff and retry only the one that failed. | Passing everything, or making the supervisor smarter. |
| **Shared facts live in one versioned place** | Workers use different values for the same assumption. | The supervisor settles shared values before dispatch. Workers record the version they used, stale ones are rerun, and versions are checked again before acting. | Letting workers message each other, or rerunning everybody. |
| **Approval at the irreversible step** | An agent can do something costly, and people should not be asked about every read. | Gate the action itself in the harness. Bind the approval to a stored, unchanged proposal with an expiry. | Approving at the start, afterwards, or on every tool call. |
| **Bounded fan-out** | Hundreds of tasks, overlapping searches or stalled workers. | Use a worker pool below the rate limit, give each worker a distinct brief and a budget, and track every task until it reports. Match the number of workers to the task. | One subagent per item all at once, or endless restarts. |
| **Timeouts and duplicates** | A worker times out, or the original and the retry both return. | Retry once inside the deadline and withhold the answer if a required check is missing. Keep one result per task key, and escalate if two disagree. | Treating “no answer” as “nothing found”, or taking the last result. |
| **Isolate by tenant and by role** | Data leaks between tenants’ subagents, or a reviewer repeats the drafter’s mistakes. | Scope the credentials and scratch space of each worker. Give a reviewer only the output, the sources and its own checklist. | Telling agents not to look, or sharing the drafter’s full context. |

### Durable Execution and State Management

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Idempotency key plus checkpoint** | A restart repeats a payment, posting or dispatch. | Create the ID before the call, save it, send it with the call and reuse it on resume. If repeating is harmless, recording finished batches is enough. | More frequent checkpoints, or asking the model whether it already did it. |
| **Sessions that survive a new host** | The agent resumes on another machine or device and has lost its history. | Keep the session in a shared store, save the session ID with the business record, and pass that ID to resume. | “Continue the latest session”, or pinning work to one host. |
| **Waiting for an event** | The agent waits hours or days for a person or a system. | Persist the state and pause. Let the event resume the run. | Keeping the process alive and polling. |
| **Resume with the right version** | The model, policy or checkpoint format changed while runs were paused. | Store the version in the checkpoint. Finish old runs on their recorded model or policy, or convert the state with a tested converter and replay samples first. | Moving every paused run to the new version at once, or restarting them all. |
| **Refresh what may be stale** | A resumed run uses old dates or old source data. | Store facts with source and date, query live facts again on resume, and redo only the parts whose data changed. | A prompt line that says “double-check dates”, or a complete rerun. |

### Architecture Selection at Scale

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Hybrid: workflow for the common path, agent for the rest** | Traces show that most cases follow the same steps and a few do not. | Code the common path and send unusual cases to the agent. Track cost and success for each route. | Moving everything to one pattern. |
| **Required steps belong in code** | The agent sometimes skips a mandatory step. | Run the steps in order from a coded workflow, and let the model interpret the results. | A firmer instruction. |
| **Keep what works** | Somebody proposes an agent, but the data show no gap. | Keep the workflow, and say what evidence would change the decision. If costs vary in the pilot, cap the spend per case and send capped cases to people. | Adopting an agent because it is more flexible. |
| **One harness as the standard** | Every team builds its own loop, tracing and retries. | Standardize the harness and shared libraries, versioned and tested in each team’s CI. Leave prompts and tools to the teams, and migrate the worst cases first. | A full rewrite, a free choice for everyone, or building your own framework. |

## Domain 2: Production Integration, Reliability, and Knowledge Grounding (20%)

### Reliability Engineering for Claude Services

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Sort the failure before you retry** | One retry path handles every error. | 429: wait for retry-after. 529 and 5xx: back off with jitter and a cap. 400: fix the request and let it fail visibly. | Retrying everything, retrying at once, or raising the rate limit when synchronized retries are the cause. |
| **Circuit breaker** | A dependency fails for a long time and workers hang on it. | Open after a sustained error or slow-call rate, fail fast, probe, then close. Keep 429 pacing outside the breaker. | A longer timeout or more workers. Opening on a single slow request or on a 429. |
| **Degrade to something safe** | The model is down, but the page or process must go on. | Show a safe substitute such as raw data, stored text or human review, and say what is missing. Prepare content ahead of time where you can. | Publishing unchecked output, or blocking the user on a live call. |
| **Read stop_reason before you use the output** | Output is cut off or empty, although the call returned 200. | On max_tokens, continue the answer or rerun it with a higher limit, and hold the result until it is complete. If the input is too large, cap it and give a paged tool for the rest. | Raising max_tokens once and hoping, or summarizing away the details that matter. |
| **A fallback has to be tested** | Traffic moves to another model, region or platform. | Send only supported features, test your prompt against the fallback model, run the same suite on both sides and rehearse failover on a schedule. Health-check regions at the gateway. | Assuming the same prompt and features work because the model name matches. |
| **Fallback inside the policy** | Failover meets residency rules, clinical limits or money. | Fail over only within the allowed region, or queue. Check rules in code whichever model answered, and narrow what it can approve alone. Send declined regulated questions to a qualified person. | Choosing availability over a stated policy. |

### Scale and Throughput Management

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Batch whatever can wait** | Results are needed by tomorrow, and cost or rate limits are the problem. | Message Batches API: half price and separate limits. Track results by custom_id, resubmit expired or errored requests, and submit in time for the deadline. | A smaller model that fails quality, or spreading realtime calls over the day. |
| **Noisy neighbor** | One tenant or job starves the others. | Bulk work goes in its own lane or workspace with a cap. Live traffic gets a quota for each tenant and a fair scheduler. A tenant may use spare capacity, but only to a set maximum. | A higher global limit or more workers on one shared queue. |
| **Overload: bound, prioritize, push back** | More work arrives than the limit can clear. | Bound the queue, serve urgent work first, and tell the rest when to return with retry-after. Accept work durably before you acknowledge it. | An unlimited first-come queue. It only turns overload into long waits. |
| **Stop retries from adding load** | Synchronized calls or duplicate retries fill the queue. | Use a shared limiter that spreads calls, backoff with jitter and a cap, a dead-letter queue, and an ID check that drops work already done. | Immediate retries, or more workers. |
| **Plan for the peak, on the limit that binds** | A forecast uses monthly averages, or only one kind of token is near its limit. | Find the binding limit. Model peak tokens per minute with a margin, and move or shorten the output that isn’t needed in the window. | Average use, or adding workers when tokens per minute are the limit. |

### Production MCP and Change Management

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Prompts are versioned releases** | Nobody can tell which wording was live, or rollback takes hours. | Keep immutable numbered versions outside the code, log the version on every request, and roll back by pointing to the previous one. | A shared document of changes, or approvals without versions. |
| **Tool changes need a deprecation window** | A parameter or an output format changes and clients depend on it. | Accept both, or add a new version beside the old one. Warn callers, watch the usage logs and remove the old one when nobody calls it. | A same-day rename, or removing it on a date whatever the logs say. |
| **Prove a new model on real cases** | A model migration is planned. | Replay recorded production cases, check the order of tool calls, test borderline cases, then use a canary with automatic rollback. | Looking only at average scores or clear-cut cases. |
| **Release criteria hold** | A canary misses one agreed criterion and one side wants to ship. | Hold the share, find out why, and promote only when the criterion is met or formally changed. | Shipping on the good average, or rolling back without looking. |
| **Remote MCP: OAuth and a gateway** | Shared tokens, access per user, or many servers to govern. | The server accepts only tokens issued for it, checks the user’s rights on each call and logs them. A gateway holds credentials, authenticates agents and records calls. | A shared token behind an IP allowlist. |
| **Same configuration everywhere** | Two platforms or routes behave differently. | Deploy prompt, tools and model IDs from one versioned file and fail on drift. Replay traffic before you change routing, and record exceptions. | Editing each platform by hand. |

### Retrieval and Knowledge Grounding at Scale

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Find the stage that fails** | Answers are wrong. Is the source indexed, retrieved, ranked, or ignored? | Right document in the top 20 but not used: rerank, or test the reranker. Not retrieved: fix indexing or search. Measure against labeled questions. | Re-embedding everything or changing the prompt first. |
| **Exact codes need keyword search** | Error codes, part numbers or IDs return near matches. | Add BM25 beside the embeddings, merge the lists and tune the weights on real queries. | A larger embedding model. |
| **Chunks must carry their context** | Chunks have lost their title, version or procedure. | Split at natural boundaries and prefix each chunk with its document context. Attach amendments to the section they change. | Retrieving many more chunks. |
| **Filter before ranking** | Results come from the wrong state, version or source. | Filter on metadata first. Classify the question and search the matching source, with a fallback when the classifier is unsure. | Hoping that the reranker will notice. |
| **Match the method to the question and the data** | Some questions are simple lookups and others need many steps, or the data change by the minute. | RAG for lookups, agentic search for multi-step questions, live API tools for data that change quickly. | One method for everything, or rebuilding the index more often. |
| **Change the embedding model with two indexes** | New and old vectors are mixed, or the service cannot stop. | Build a second complete index with one model, validate it, then switch traffic. | Embedding only the new documents with the new model. |
| **Citations and saying “not covered”** | Reviewers can’t tell which answers to trust, or claims lack support. | Pass documents with citations enabled, check each claim against its cited passage in code, show the version, and define a reply for “no source covers this”. | Requiring a citation without checking it, or a prompt that says “answer only from the sources”. |

## Domain 3: Observability and Production Monitoring (12%)

### Telemetry and Instrumentation

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **One trace per run, a span per step** | A run is slow or fails and the log has one line. | Root span with the run ID, child spans for each model and tool call, and trace context passed through queues. | Matching by timestamp, or asking the agent what was slow. |
| **Trace without exposing content** | Privacy rules forbid sending content to the tracing platform. | Send metadata only, with a random case ID. If you need the content, keep it in your own controlled store, or strip identifiers in a collector inside your network. | Encrypting or shortening the content and sending it anyway. |
| **Evidence for each answer** | Somebody must later show which source supported an answer. | Log the IDs and versions of the retrieved passages and link them to the claim. Keep patient or client text on its own shorter schedule. | Storing every full prompt for years. |
| **Tokens by owner and by type** | Finance asks who caused the increase. | Record the usage block and the model for each response, tagged with service, feature or group. | Estimating from a sample or from request counts. |
| **Cache diagnostics** | Cache reads are low and nobody knows why. | Log cache reads and writes for each request, and compare two consecutive requests to find the part that changed. | Extending the cache lifetime or reverting everything. |
| **Keep metric labels bounded** | One metric series per item overloads the metrics system. | Labels only for a few fixed values, such as model or outcome. Item IDs go on spans and logs. | Putting the item ID in a metric label. |

### Production Monitoring and Alerting

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Green dashboards, worse answers** | Uptime and latency are fine, but complaints or escalations rise. | Grade a sample of live answers, track the outcome users care about, split it by prompt version, and alert on a sustained drop. | More latency or CPU alerts. |
| **Alert on burn rate, not on blips** | Scores are noisy or alerts fire all the time. | Set an SLO and alert on the rate over a rolling window. Single low scores go to a review queue. | Lowering the threshold, or paging on every low score. |
| **Break the average down** | One important tenant fails while the global number looks fine. | SLIs and burn-rate alerts for each tenant tier. | A stricter global threshold. |
| **Compare each identity with its own past** | One key or account suddenly behaves differently, but total traffic varies. | Baseline each key or account by time of day and season, and alert on departures from it. | A fixed fleet-wide limit, or muting alerts in busy weeks. |
| **Measure cost and freshness too** | Cost rose after a release, or answers rest on old data. | Split tokens by type, model and size before and after the release. Track cost per resolved task. Alert on the age of the newest source. | Total spend only, or waiting for the job to log an error. |

### Trace Analysis at Scale

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Compare groups, not single traces** | Engineers have read dozens of traces and see no pattern. | Group all runs, good and bad, by recorded attributes, and compare failure rates. | Reading more failed traces. |
| **Rates need a denominator** | A tool shows the most errors, but it is also used the most. | Divide by total calls, and chart the rate over time. | Ranking by raw counts. |
| **Tail sampling plus a random sample** | Failures are missing from the stored traces, or percentiles are biased. | Decide after the run: keep every failure, plus a uniform random share. Compute rates and percentiles from the random part only. | Raising the random rate, or keeping only the errors. |
| **Control for the mix** | Traffic shifted, or two factors changed together. | Compare within each type, or hold one factor fixed while the other varies. Weight by the live share when you estimate totals. | Comparing overall averages. |

## Domain 4: Advanced Debugging and Incident Response (10%)

### Incident Response and Learning Loops

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Stop the harm first** | A release is hurting users and the cause is not known yet. | Roll back to the last good version now, list what was affected, then debug offline. | Patching the live prompt, comparing traces while it stays live, or waiting for the root cause. |
| **When a plain rollback is not possible** | Rollback is slow, would break a mandate, or two changes depend on each other. | Send only the risky cases to people or to a safe default until the fix ships. Roll back prompt and schema together as one tested pair. | Keeping everything live to “collect more data”, or reverting only one half of a matched pair. |
| **Tell the people who may act on it** | Wrong output has already been sent, published or quoted. | Contact them now. Say what is withdrawn or corrected and when the next update comes. Fix the cause before the next issue. | A footnote in the next report, or silence until the analysis is finished. |
| **Size it and find where it starts** | Nobody knows how many cases are affected or why. | Measure the rate over time by type, line its start up with releases, and look at the group where complaints cluster. | Guessing a cause and fixing it before you check the scope. |
| **Turn the incident into a test and an alert** | The issue is fixed and the question asks what comes next. | Add the failing case plus variants to the regression suite and gate on them. Add a monitor on the business outcome that would have caught it. | Adding only the single case, or another latency and error alert that would have stayed green. |
| **A postmortem names gaps, not people** | The postmortem blames a person or has no actions. | Name the missing gate and the detection gap, give each action an owner, and version anything that reached production untested. | “Be more careful next time.” |

### Complex Failure Diagnosis

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Look at what the model received** | The model seems to forget or invent, and prompts have not changed. | Read the real payload and tool results. Check the harness code that trims history or turns errors into empty results. | A better model or a firmer prompt. |
| **The tool hides something** | The result is cut off, stale or incomplete, and the model reasons correctly on it. | Fix the tool: state truncation and totals, drop stale cache entries, and compare the parser output before and after an upgrade. | Telling the agent to be careful. |
| **The source is wrong or outdated** | Answers follow a repealed or superseded document. | Fix the index: remove it or tag its status, filter to the version in force, and rank with exact identifiers. | Telling the model to prefer the newest document when nothing shows a date. |
| **Intermittent failure** | The same input sometimes fails. | Run it many times, measure the rate and compare failing with passing runs. | Closing it after one clean replay. |
| **Concurrency** | Results are swapped or stale only under load. | Suspect shared state. Reproduce it with production concurrency, and commit only if the version has not changed. | A stronger prompt about matching IDs. |
| **Isolate one factor** | Two possible causes changed together. | Cross them: old and new prompt on old and new questions, with the model fixed. Correct one input and replay. | Reverting both, or asking the model why. |
| **Refusals are their own class** | Items disappear or count as outages, and stop_reason says refusal. | Count refusals separately and route them to people or to an approved fallback. | Logging them as errors, or retrying them. |

## Domain 5: Evaluation Engineering and Quality Assurance (12%)

### Evaluation System Design

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Every known failure becomes a test** | Old errors come back in new releases. | Turn each confirmed fix into a case and block releases in CI when it fails. | Larger manual spot checks. |
| **The test set must look like production** | Scores are high while users complain. | Add labeled cases from real traffic, sized by type, and relabel when categories change. Report results by slice. | More easy cases, or a lower threshold. |
| **Saturation and contamination** | Everything passes, or prompt examples come from the golden set. | Replace always-passing cases with harder ones from real failures. Remove the overlap, set a new baseline and block overlap in CI. | Celebrating the higher score. |
| **Gates that mean something** | Builds pass on a rerun, or one weak category hides in a better average. | Measure the normal spread and block only on drops beyond it. Set a minimum for each safety-critical category. | Rerunning until it passes, or an average alone. |
| **Agents: grade the end state and the path** | The report looks good, but the agent did something forbidden. | Run in a sandbox, check the final state, and check the transcript in code for forbidden or skipped steps. | Judging only the final report. |
| **Retrieval: score each stage** | One score can’t say what to fix. | Retrieval precision and recall against known sources, plus groundedness of the claims. | Answer similarity only. |

### LLM-as-Judge Engineering

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Calibrate before it gates** | A judge is about to block releases and nobody has compared it with people. | Measure agreement with independent, blind human labels on a held-out set. Set a minimum first. | Trusting it because it is consistent or because the model is larger. |
| **People must agree first** | Human raters disagree with each other. | Write specific criteria with examples, relabel until they agree, then calibrate the judge. | Tuning the judge to pooled, inconsistent labels. |
| **Split the rubric** | One overall score is noisy or favors long answers. | Separate pass or fail criteria, each defined with examples and judged on its own, with reasoning before the verdict. | Adding “also consider X” to one overall score. |
| **Position and self-preference bias** | The judge prefers the first answer, or answers from its own model. | Run both orders and count only the verdicts that agree. Hide names and use a different model as the judge. Then measure again. | A prompt line that says “ignore the order”. |
| **Raw agreement misleads** | Most items are good, so a judge that passes everything looks accurate. | Use chance-corrected agreement, and check how many bad items it catches and how many blocks are right. | Choosing the judge with the highest raw agreement. |
| **The judge itself changed** | The judge model was upgraded and scores moved. | Score the same labeled set with both versions, keep the old gate until then, pin the version and mark the break in the trend. | Reading the jump as better quality. |

### Online Quality Measurement

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Match the metric to the task** | One score covers extraction, summaries and actions. | Extraction: field accuracy. Agent: the end state in the target system. Retrieval: citations traceable to the sources. Generation: a rubric. | Politeness or helpfulness for a task with a right answer. |
| **Use the corrections people already make** | Users edit or flag outputs and nobody uses the data. | Compare output with the approved value, label the failure types and feed them into the eval set. | Counting clicks alone. |
| **Sample at random, and review blind** | Feedback or reviewed cases come from an unusual group. | Score a random sample, redacted first, by reviewers who don’t see the model’s answer. Keep it out of the prompt examples. | Reviewing only complaints. |
| **Spend the judging budget where the risk is** | A small, important group is hardly sampled. | Stratify: sample that group more, then reweight the overall number. | A slightly higher uniform rate. |
| **Clean comparisons** | Comparing two prompts on live traffic. | Try it in shadow first. Randomize, use the user as the unit, measure the real goal and the harm, and separate novelty from lasting effect. | Declaring a winner on a convenient metric. |

## Domain 6: Cost and Latency Optimization at Scale (8%)

### Cost Architecture at Scale

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **The stable part goes first** | Cache reads are near zero although the content repeats. | Shared, unchanging content first, then the breakpoint. Names, dates and IDs go after it. | A longer cache lifetime while the prefix still changes. |
| **Cache plus batch** | A large nightly job with a shared preamble. | One-hour cache on the preamble and the Batches API. Keep urgent work realtime, with a cut-off time to rerun what is late. Skip what has not changed. | A cheaper model when quality must hold. |
| **Route by difficulty, escalate on checks** | Most requests are simple and a few need the strong model. | Easy types go to the faster tier. A failed code check moves the request up. | Letting the model’s stated confidence decide. |
| **Budgets at the right level** | One team, region or tenant uses up everyone’s budget. | Meter by origin, warn at set shares, then throttle. Give each its own limit and keep room for critical work. | One organization-wide cap that stops everybody. |
| **Forecast from tokens and volume** | Finance scaled last year’s bill or an average. | Volume by segment, times measured tokens of each type, times that type’s price. Include peaks. | One average cost multiplied by growth. |

### Latency Engineering

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Find where the time goes** | The answer is slow and several fixes are proposed. | Act on the longest part of the trace: retrieval, thinking, tools or output length. | A fix for a part that is already fast. |
| **First token: stream and cache** | Users stare at an empty screen. | Stream the output and cache the stable prefix. Warm the cache before a known peak. | A progress bar, or a smaller model that failed on quality. |
| **Total time: parallel tools** | Independent lookups run one after another. | Run them together and return all the results in one user message. Keep the order where one needs another’s result. | Streaming, when users need the complete answer. |
| **Set effort for each route** | Thinking takes most of the time on simple requests. | Low effort for simple routes, high for the difficult ones, as the evals support. | One effort level for everything. |

## Domain 7: Runtime Guardrails and Production Security (11%)

### Identity, Secrets, and Audit at Scale

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **One identity per agent, with only what it needs** | Agents share a service account or key, or an agent can reach more than its task. | Give each agent its own identity, scoped credentials and only the tools for its role. | Logging the shared account, or listing the allowed endpoints in the prompt. |
| **Replace static keys with federation** | Static API keys sit in CI, cloud instances or a second environment. | Use workload identity federation: exchange the platform’s signed token for a short-lived one, map each workload to its own account, then retire the key. Each issuer gets its own rule. | A secrets manager with rotation. It is still a long-lived shared secret. |
| **Act on behalf of the person** | The tool uses one powerful account for every user, or a session is shared. | Pass the signed-in user’s identity, and the case reference, into each tool call. The target system enforces that person’s rights. | Telling the model which user it serves and trusting it to filter. |
| **Keep secrets away from the model** | A key appeared in a transcript, prompt or tool output. | The tool’s backend adds the credential outside the agent. Make it short-lived and scoped to the task. | Redacting transcripts or adding a prompt rule. The model still holds the key. |
| **An audit record that rebuilds the decision** | Auditors must know who, what, why and on whose behalf. | One append-only structured record per action: identity, session, policy version, inputs used, tool arguments, person served and trace ID. | Token counts, full chat dumps, or a reason written by the agent. |

### Runtime Guardrail Systems

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Enforce in code at the action** | The prompt already forbids it and it happened anyway. | A hook or the tool itself checks the real action, denies it, and blocks if the check cannot run. Limits also count split orders. | A stronger prompt, or matching the text of a command. |
| **Approve the risky step only** | People approve everything and it is slow, or nothing is approved. | Gate the irreversible or high-impact action. Let reads and safe steps run. | Approval on every step. |
| **Redact where data moves** | Personal data reach a partner, memory or a report. | Redact on ingestion and again on the outbound call. Keep identifiers where the agent needs them. | Redacting only the final report, or asking the partner to do it. |
| **Sandbox with only what is needed** | The agent runs code or browses near production. | Isolated container, read-only data, no production credentials, and egress through an allowlist. | Logging the queries, or a rule against connecting. |
| **Tune thresholds on labeled data** | The filter blocks good requests and misses bad ones. | Measure both error rates for each category and set a threshold for each. | One global threshold. |
| **Check facts before publishing, and route refusals** | A draft states something no record supports, or the model declines. | Compare the draft with the system of record and hold mismatches. Send refusals to a qualified person and count them. | Retrying a refusal, or an unvalidated fallback. |

### Threat Defense and Adversarial Testing for Agentic Systems

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Break the dangerous combination** | Private data, untrusted input and a way to send data out. | Remove or control one in code: recipient allowlist, fixed message schema, case-scoped lookups, images only from your own domains. | An injection filter or a prompt rule as the only defense. |
| **Take away the final action** | An agent reads untrusted content and can also publish, trade or close. | It proposes, and a person confirms outside the model. | Trusting the agent to spot the attack. |
| **Treat MCP servers like software** | Tool definitions can change, or new tools appear. | Review and pin a version, allow tools by name, review again on update, and sandbox it with minimal network access. | Trusting it because the code was clean last time. |
| **Protect memory** | Injected text can be saved and used later. | Save only what the user said directly, and refuse sensitive fields. | Turning memory off when users need it. |
| **Red-team the real path** | The test plan types jailbreaks into the chat box. | Plant instructions in the documents, emails and logs that the agent reads. Use working tools and synthetic data, and check the effects. Map the results to OWASP and NIST AI RMF. | Testing only the chat, or with the tools off. |

## Domain 8: Agent Fleet Operations for Software Delivery (10%)

### Parallel Agent Orchestration for Engineering Work

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **One worktree and environment for each agent** | Several sessions share a checkout or a port. | Give each its own worktree, branch, dependencies and port. | Separate branches in one checkout. |
| **Shared change first** | Many tasks depend on the same header, type or copybook. | Do it once, merge it, then fan out with that file closed to edits. | Letting each agent change it and merging later. |
| **Generated files last** | Every branch conflicts on a lockfile or navigation file. | Leave it out of the branches and regenerate it once after the merge. | Resolving the conflicts by hand. |
| **Queue shared resources** | Agents collide on a test bench or a remote state. | One agent at a time, with a reset between runs. | More worktrees. The conflict is outside them. |
| **Read the fleet’s failures** | A few agents burn tokens on the same error. | Stop them, fix the shared cause in the brief, and relaunch with a cap and an escalation rule. | Letting them go on, or relaunching unchanged. |

### Verification and AI Code Review Operations

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Shadow first** | An AI reviewer is new and nobody has measured it. | Hide its findings from reviewers, compare them with human results, then decide. | Gating on day one, or showing the comments and biasing the comparison. |
| **Gate by category** | It is accurate on some findings and poor on others. | Block only on the categories that met the bar, and keep the rest as comments. | All or nothing. |
| **Aim people at the risk** | Reviewers can’t read everything. | Require human approval for changes that touch production or safety, and let low-risk ones merge on AI review. | Equal, shallow review for all. |
| **Check the checkers** | Approvals take minutes, or tests pass but prove little. | Reviewers write down their own findings first, then open the AI’s. Use mutation testing to expose weak tests. | A higher coverage target. |

### Unattended and Event-Driven Agent Operations

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Split safe from risky** | A first responder may act at night. | It reruns, diagnoses and reverts flags alone. A person approves reverts and rollbacks, and the tool enforces that. | Approval for everything, or notification after the fact. |
| **A stop rule, not just a budget** | An agent repeats a failing step all night. | Stop after no progress, save the state and notify someone. The scheduler reports failures. | A larger budget, or a prompt that says “email us if it fails”. |
| **One incident, one report** | Many branches or pages for one cause. | Group related failures, post a single report that proposes one fix at most, and escalate if nobody responds. | Shorter messages. |
| **Survive restarts** | Long jobs restart and repeat or lose work. | Commit each verified batch, update a progress file and read it first. No pushes to main. | Relying on compacted history. |

### Organization-Wide Coding Agent Configuration

| Concept | You see | Choose | Not |
| --- | --- | --- | --- |
| **Managed settings for anything mandatory** | A rule must hold for every developer. | Put it in managed settings: deny rules, allowManagedPermissionRulesOnly, and disableBypassPermissionsMode set to “disable”. | User or project settings, or CLAUDE.md. Developers can change them. |
| **Allowlist MCP servers** | Unreviewed servers appear in user settings. | allowedMcpServers in managed settings, matched by URL or command, with allowManagedMcpServersOnly on. Review useful servers and add them. | A written policy, or matching by name only. |
| **One gateway and one collector** | Traffic or telemetry goes to many places. | Set the endpoint, provider and OpenTelemetry collector in managed settings. Block direct API hosts at the network edge. | Asking each team to configure it. |
| **Shared Skills and plugins need an owner** | Copies drift, or installs follow the latest commit. | An internal marketplace with an owner, review, tests and pinned versions. | A wiki page to copy from. |

## Stop reasons and errors

| Signal | What to do |
| --- | --- |
| tool_use | Run the tool and return the result |
| max_tokens | Raise the limit or continue. Never resend unchanged |
| model_context_window_exceeded | Treat as truncated, then compact or trim |
| refusal | Read stop_details, then use a safety path or a permitted fallback model |
| pause_turn | Send the content back unchanged to continue |
| schema_enforcement_failed | Discard the response and run none of its tool calls |
| 400 | Fix the request. Do not retry |
| 429 with retry-after | Wait, then retry with a cap |
| 429 with no retry-after | May be the monthly spend cap, which retrying cannot fix |
| 529 or 5xx | Back off with jitter, then circuit breaker or fallback |
