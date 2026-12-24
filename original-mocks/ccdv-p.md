# CCDV-P: original mock questions

29 questions, most built on seven shared scenarios. Generated with Claude from the official blueprint. Unofficial; not items from the real exam. For a timed version, download [ccdv-p.html](./ccdv-p.html) and open it.


### Question 1

A long-running claims agent saves a checkpoint after every completed step. One step calls an issue_refund tool backed by a payments API. During a deploy, several workers are killed and their sessions resume from the last checkpoint. The next day, finance finds that 14 customers were refunded twice. Traces show that in each case the first refund succeeded, but the worker died before the step's checkpoint was written. Which change best prevents this from happening again?

**Select one.**

- **A.** Write checkpoints more often, including one immediately after each tool call returns, so that less work is replayed on resume.
- **B.** Save a unique operation ID before the call, and send it as an idempotency key that the payments API uses to reject duplicates on replay.
- **C.** Add an instruction to the resume prompt telling the agent to review the conversation history and not repeat any refund already issued.
- **D.** Restart interrupted sessions from the beginning instead of the last checkpoint, so that the agent rebuilds a consistent state.

<details><summary>Answer</summary>

**B.** The crash falls between the side effect and the checkpoint, so on resume the agent cannot tell that the refund already happened. No checkpoint frequency removes that gap. The call itself has to be safe to repeat, which means a stable operation ID saved before the call and sent as an idempotency key.

- **A** (wrong): This narrows the window but does not close it. A worker can still die after the refund succeeds and before the checkpoint is written.
- **B** (right): The replayed call carries the same key, so the payments API recognizes it and does not pay twice, wherever the crash happened.
- **C** (wrong): The history was never saved, so there is no record of the refund to review. A prompt is also not an enforceable control for an irreversible action.
- **D** (wrong): Replaying from the start repeats every earlier side effect as well, which makes duplicates more likely.

Domain 1, Advanced Agent Architecture and Orchestration: Durable Execution and State Management

</details>


## Scenario: Motor claims at an insurer

An insurer runs a motor claims system on Claude. A supervisor agent receives each claim and delegates to three subagents: one reads the policy, one assesses photos and repair estimates, and one searches earlier claims for fraud signals. The supervisor combines their findings and calls a payment tool for claims under 2,000 euros. Larger claims go to a human adjuster. A claim takes four to nine minutes. The service runs on containers that the platform team replaces several times a day during deployments, and about 11,000 claims arrive on a normal weekday. Finance reconciles payments every evening. The compliance team requires that every payment can be traced to the findings behind it.


### Question 2

In a review of paid claims, auditors find 40 with known fraud signals. In each, the fraud subagent's search had timed out and it returned an empty list, which the supervisor read as a clean history. Which change best prevents these payments?

**Select one.**

- **A.** Give the supervisor a longer brief that explains fraud patterns, so that it questions claims whose history looks unusually clean.
- **B.** Move the fraud subagent to a more capable model tier, so that it reasons better about the earlier claims that it does retrieve.
- **C.** Have each subagent return a status with its findings, and have the harness hold payment when any status is failed or partial.
- **D.** Raise the fraud search timeout to five minutes, so that slow searches have enough time to return a complete list of claims.

<details><summary>Answer</summary>

**C.** The subagent had no way to say that the search did not finish, so failure and “nothing found” looked the same. The return contract needs an explicit status, and the harness must act on it.

- **A** (wrong): The supervisor still receives an empty list and cannot tell a timeout from a true negative.
- **B** (wrong): The search timed out before there was anything to reason about. Model capability is not the cause.
- **C** (right): An explicit status separates a failed search from a clean one, and the hold is enforced in code, not left to the model.
- **D** (wrong): This makes timeouts rarer, but the next one is still read as a clean history.

Domain 1, Advanced Agent Architecture and Orchestration: Multi-Agent Orchestration

</details>


### Question 3

Finance finds 23 claims paid twice last month. In every case a container was replaced after the payment tool returned but before the next checkpoint was written, and the resumed run paid again. Which change fixes this?

**Select one.**

- **A.** Write a checkpoint after every model turn instead of after every completed phase, so that less work is repeated on resume.
- **B.** Tell the resumed agent in its prompt to check whether the claim already looks paid in its history before calling the tool.
- **C.** Schedule deployments outside working hours, so that containers are not replaced while any claims are still being processed.
- **D.** Save an operation ID for each payment before calling the tool, and have the payment service reject any ID it has already processed.

<details><summary>Answer</summary>

**D.** The gap sits between the side effect and its record, so no checkpoint schedule can close it. A stable operation ID, saved first and enforced by the payment service, makes the replay harmless.

- **A** (wrong): The gap between payment and record gets smaller, but a replacement can still land inside it.
- **B** (wrong): The payment never reached the saved history, so the agent sees no sign of it. It is also only an instruction.
- **C** (wrong): Fewer replacements happen, but crashes and node failures still cause the same double payment.
- **D** (right): The resumed run sends the same ID, so the payment service recognises the repeat and pays only once.

Domain 1, Advanced Agent Architecture and Orchestration: Durable Execution and State Management

</details>


### Question 4

During a surge, claims start failing. Logs show three kinds of response: 429 errors with a retry-after header, 529 overloaded errors, and HTTP 200 responses whose stop_reason is max_tokens. All three go through one path that resends the same request at once, up to five times. Which two changes should the team make? Select two.

**Select two.**

- **A.** Treat a max_tokens response as an overload signal, and send that claim to the back of the queue to run again later.
- **B.** Open the circuit breaker on the first 429, so that all claims stop until an engineer confirms the service has recovered.
- **C.** Raise the retry count from five to ten for every failure, so that each claim has more chances to get through the surge.
- **D.** Check stop_reason on every 200 response, and continue or raise the output limit when the text was cut at max_tokens.
- **E.** Wait for the retry-after period on 429s, back off with jitter on 529s, and cap the attempts made for both of them.

<details><summary>Answer</summary>

**D and E.** Each class needs its own handling. Capacity errors need waiting and a cap, while a truncated response is a successful call whose output is incomplete, so the same request will be cut off again.

- **A** (wrong): The response was cut by the request’s own limit. Running it later gives the same truncated text.
- **B** (wrong): A 429 is pacing, not an outage. Stopping every claim turns a short wait into downtime.
- **C** (wrong): More immediate retries add load during the surge and never fix a truncated answer.
- **D** (right): A truncated answer returns 200, so only stop_reason reveals it. Resending the same request would be cut at the same point.
- **E** (right): This follows the server’s own signal and spreads the retries, so the surge is not made worse.

Domain 2, Production Integration, Reliability, and Knowledge Grounding: Reliability Engineering for Claude Services

</details>


### Question 5

After a release, some repair estimates are assessed in the wrong currency. The photo subagent's trace shows that its brief never stated the currency, although the supervisor had read it from the policy. The subagent assumed euros. Where did the failure originate?

**Select one.**

- **A.** In the supervisor’s delegation, because it knew the currency and left it out of the brief that it wrote for the worker.
- **B.** In the model tier used for photo work, because a more capable model would have inferred the currency from the photos.
- **C.** In the policy subagent, because its findings reached the supervisor without a clear statement of the currency.
- **D.** In the photo subagent, because it should have refused to assess an estimate that has no stated currency at all.

<details><summary>Answer</summary>

**A.** Walk the trace to the first divergence. The supervisor held the fact and did not pass it on, so everything after that point followed from an incomplete brief.

- **A** (right): This is the first point where the information was lost, so the fix belongs in the brief’s required fields.
- **B** (wrong): A larger model would still be guessing. The correct value was available and was not passed on.
- **C** (wrong): The trace shows that the supervisor had already read the currency, so this step worked.
- **D** (wrong): Asking would have been a useful safeguard, but the fault began earlier, when the brief left out a known fact.

Domain 4, Advanced Debugging and Incident Response: Complex Failure Diagnosis

</details>


## Scenario: Telecom support assistant

A telecom operator runs a support assistant on Claude for home broadband customers. It retrieves passages from 9,000 help articles with embedding search, passes the top eight to the model, and streams nothing: the customer sees a spinner until the whole answer is ready. The system prompt and tool definitions total about 14,000 tokens and are the same for every request. About 60,000 conversations happen each day. A weekly quality report is built from 200 conversations scored by an LLM judge. Dashboards cover uptime, error rate and p95 latency, and all three have been within target for the past quarter.


### Question 6

Customers who type a router error code such as “E-4417” often get advice for a different code. The right article is indexed, but it is missing from the top eight for these questions. General questions work well. Which change should the team make first?

**Select one.**

- **A.** Add keyword search beside the embeddings and merge the two result lists, so that articles with the exact code rank high.
- **B.** Re-embed all 9,000 articles with a newer embedding model, so that similar error codes are placed further apart.
- **C.** Tell the model in the system prompt to answer only when the article mentions the same error code as the customer.
- **D.** Add a reranker over the current top eight, so that the most relevant of the retrieved articles is always placed first.

<details><summary>Answer</summary>

**A.** The failure is at the retrieval stage and only for exact identifiers. Embeddings place similar codes close together, so exact matching has to be added.

- **A** (right): Keyword matching finds the literal code, while embeddings keep serving general questions.
- **B** (wrong): This is a large change with no assurance that near-identical codes will separate.
- **C** (wrong): This may stop some wrong advice, but the customer still does not get the right article.
- **D** (wrong): The right article is not among the eight, so reordering them cannot bring it in.

Domain 2, Production Integration, Reliability, and Knowledge Grounding: Retrieval and Knowledge Grounding at Scale

</details>


### Question 7

Repeat contacts within 24 hours have risen by a third in three weeks, yet no alert fired and every dashboard is green. The weekly report arrived too late to help. Which addition would have caught this earliest?

**Select one.**

- **A.** Add an alert on any single conversation that the judge scores below three, so that an engineer can look at it at once.
- **B.** Tighten the p95 latency alert and add CPU alerts for the retrieval service, so that slow answers are noticed sooner.
- **C.** Score an hourly sample of live answers for groundedness and resolution, and alert when the error budget burns fast.
- **D.** Double the weekly report to 400 conversations, so that the quality score it gives has a smaller margin of error each time.

<details><summary>Answer</summary>

**C.** The dashboards measure whether the service responds, not whether it helps. A quality indicator needs the same treatment as uptime: a continuous sample, a target and an alert.

- **A** (wrong): At this volume, single low scores are constant noise and do not show a trend.
- **B** (wrong): Latency was in target the whole time. The problem is answer quality.
- **C** (right): A continuous quality signal with a burn-rate alert shows a decline within hours or days.
- **D** (wrong): The estimate improves, but the news still arrives a week later and nobody is paged.

Domain 3, Observability and Production Monitoring: Production Monitoring and Alerting

</details>


### Question 8

Traces show that a typical answer takes nine seconds: 0.4 for retrieval, 2.1 until the first token, and 6.5 to generate the text. Customers complain that they stare at a spinner. The answers must keep their current length. Which pair of changes best improves what customers experience?

**Select one.**

- **A.** Lower max_tokens until answers finish in five seconds, and ask the customer to reply if they need the remaining text.
- **B.** Stream the answer as it is written, and cache the fixed prompt and tool definitions so that the first token arrives sooner.
- **C.** Move the traffic to the Message Batches API, and show each customer the answer as soon as their batch has finished.
- **D.** Run retrieval in parallel with a second query, and return the merged passages to the model in a single user message.

<details><summary>Answer</summary>

**B.** The complaint is about waiting with nothing on screen. Streaming shows text at the first token, and caching the shared 14,000-token prefix brings that first token closer.

- **A** (wrong): This cuts answers off, which breaks the requirement to keep their length.
- **B** (right): Customers start reading at the first token, and a cached prefix shortens the time to reach it.
- **C** (wrong): Batches are for work that can wait. They would make a live chat far slower.
- **D** (wrong): Retrieval takes 0.4 of nine seconds, so there is almost nothing to gain there.

Domain 6, Cost and Latency Optimization at Scale: Latency Engineering

</details>


### Question 9

The team wants the judge's score to block releases. Two support leads scored the same 150 conversations and agreed with each other on 88 percent. The judge agrees with them on 61 percent, and it favours longer answers. What should the team do before the judge can block a release?

**Select one.**

- **A.** Run it three times per answer and use the majority verdict, so that the random variation in its scores is averaged out.
- **B.** Let it block releases now with a lower passing score, so that its disagreements with the leads cause fewer false blocks.
- **C.** Replace it with a more capable model and let that judge block releases, because a larger judge has less length bias.
- **D.** Revise its prompt against the leads’ labels, correct for length, and confirm its agreement on a held-out set before gating.

<details><summary>Answer</summary>

**D.** Human raters agree with each other, so the rubric is usable and the judge is the weak part. It needs calibration against those labels, confirmed on data it was not tuned on, before it gets authority.

- **A** (wrong): Repetition makes the judge more consistent, but a consistent length bias stays.
- **B** (wrong): A lower bar does not make the verdicts right. It only changes which errors get through.
- **C** (wrong): A larger model may still be biased. Its agreement with people has to be measured first.
- **D** (right): This targets the known bias and proves agreement on unseen cases before the judge gets authority.

Domain 5, Evaluation Engineering and Quality Assurance: LLM-as-Judge Engineering

</details>


### Question 10

At 14:00 a prompt change goes live. By 14:20 the assistant is telling some customers to factory-reset routers that hold business settings. The previous prompt version is in the registry and can be restored in a minute. The cause is not yet known. What should the on-call engineer do first?

**Select one.**

- **A.** Add a sentence to the new prompt that forbids factory-reset advice, and watch the next hour of traffic for more cases.
- **B.** Restore the previous prompt version now, keep the traces from the affected period, and then investigate the cause offline.
- **C.** Open a postmortem with the support leads, and agree on a regression test before anything in production is changed again.
- **D.** Compare the two prompt versions line by line to find the faulty wording, and then release a corrected version of the prompt.

<details><summary>Answer</summary>

**B.** Customers are being harmed now and a fast, reversible step exists. Mitigate first, keep the evidence, then investigate.

- **A** (wrong): This is an untested change made during an incident, and it leaves the unknown cause live.
- **B** (right): The rollback stops the harm in a minute, and the saved traces still allow a full diagnosis.
- **C** (wrong): The postmortem and the regression test matter, but only after the harm has stopped.
- **D** (wrong): Customers keep getting harmful advice for as long as the comparison takes.

Domain 4, Advanced Debugging and Incident Response: Incident Response and Learning Loops

</details>


## Scenario: Contract review platform

A software company sells contract review to 300 law firms. All firms share one Claude workspace and one application service. Each request carries a 30,000-token clause library that is the same for every firm, then the firm's own playbook, then the contract. Lawyers review single contracts interactively, and firms also upload bulk sets of up to 20,000 contracts for due diligence, with results expected the next morning. Several firms have a contract term that forbids storing document text outside the review database. The application calls a document server through MCP, using one service credential that can read every firm's files.


### Question 11

When one firm uploads a bulk set, lawyers at other firms see 429 errors on interactive reviews. The workspace is reaching its input token limit. Which change best protects interactive work?

**Select one.**

- **A.** Retry interactive requests that receive a 429 with exponential backoff, so that they succeed once the bulk set is done.
- **B.** Limit every firm to 1,000 contracts per upload, so that no single bulk set is large enough to reach the workspace limit.
- **C.** Send bulk sets through the Message Batches API, and give each firm a fair share of the queue for interactive requests.
- **D.** Ask for a higher input token limit for the workspace, sized to the largest bulk set that any firm has uploaded so far.

<details><summary>Answer</summary>

**C.** Bulk work can wait until morning and interactive work cannot. Batches have their own limits, and fair scheduling handles the remaining interactive traffic.

- **A** (wrong): A bulk set can run for hours, so lawyers would wait behind it.
- **B** (wrong): This breaks the due diligence product, and several smaller uploads would still add up.
- **C** (right): Batches use separate limits and meet the next-morning deadline, and per-firm shares stop one firm from crowding out others.
- **D** (wrong): The next larger upload fills the new limit, and one firm can still starve the others.

Domain 2, Production Integration, Reliability, and Knowledge Grounding: Scale and Throughput Management

</details>


### Question 12

A penetration test shows that a crafted contract can make the assistant request another firm's file by its ID, and the document server returns it. Which two changes together close this path and leave a usable record? Select two.

**Select two.**

- **A.** Record each file request in an append-only log with the user, firm, file ID, decision and trace ID, including refusals.
- **B.** Screen each uploaded contract with a classifier, and reject those that appear to contain instructions for the model.
- **C.** Rotate the shared service credential every week, so that a leaked credential can be used only for a short time after.
- **D.** State the current firm’s ID in the system prompt, and instruct the model never to request a file from any other firm.
- **E.** Pass the signed-in lawyer’s identity to the document server, and have the server return only files that person may open.

<details><summary>Answer</summary>

**A and E.** The server returns the file because its credential can read everything. Scope has to come from the signed-in user’s identity and be enforced by the server, and the audit record must name that user.

- **A** (right): Each access can be tied to a person and a request, and refused attempts become visible.
- **B** (wrong): A classifier is a useful extra layer, but it misses some attacks and the server would still return the file.
- **C** (wrong): The credential did not leak. It is simply allowed to read every firm’s files.
- **D** (wrong): The crafted contract already shows that instructions can be overridden.
- **E** (right): The server enforces the boundary, so a manipulated model cannot widen its own access.

Domain 7, Runtime Guardrails and Production Security: Identity, Secrets, and Audit at Scale

</details>


### Question 13

The team wants traces to debug slow and failed reviews. The firms with the storage term have asked for proof that no document text is kept. Which tracing design meets both needs?

**Select one.**

- **A.** Store full traces encrypted with a key for each firm, so that no other customer can read the document text in them.
- **B.** Turn tracing off for those firms, and ask their lawyers to send a description whenever a review is slow or has failed.
- **C.** Store the first 200 characters of each document in the trace, so that engineers can see which contract was affected.
- **D.** Record spans with timings, token counts, stop reasons, versions and request IDs only, and test that no text is kept.

<details><summary>Answer</summary>

**D.** Most debugging needs are met by metadata: timing, token counts, stop reasons and versions. Document text is not needed, and any stored copy of it breaks the term.

- **A** (wrong): Encrypted document text is still stored document text, which the term forbids.
- **B** (wrong): This meets the term, but the team can no longer debug those firms’ reviews.
- **C** (wrong): A truncated excerpt is still document text, so the term is broken.
- **D** (right): Metadata is enough to locate slow and failed steps, and the test provides the proof the firms asked for.

Domain 3, Observability and Production Monitoring: Telemetry and Instrumentation

</details>


## Scenario: Coding agents at a retailer

A retailer with 240 developers uses Claude Code across 60 repositories. Teams run agents interactively, and a nightly job starts unattended agents that upgrade dependencies and open pull requests. This quarter the platform team plans to migrate the storefront's payment library, which touches 14 services and one shared types package. An AI reviewer comments on pull requests and does not block merges. Developers can edit their own user and project settings. Production database credentials are kept in a secrets manager, and one team has added a script that loads them into the shell for debugging.


### Question 14

The platform team wants agents to migrate the 14 services in parallel. In a trial, each agent changed the shared types package in its own way and most branches conflicted. Which plan should the team follow?

**Select one.**

- **A.** Run all the agents in one checkout, so that each of them sees the changes to the shared types as soon as they are made.
- **B.** Run one agent per service in its own worktree, and have a final agent resolve the conflicts in the shared types package.
- **C.** Migrate and merge the shared types first as one task, then run one agent per service in its own worktree on that base.
- **D.** Have one agent migrate all 14 services in a single session, so that only one version of the shared types ever exists.

<details><summary>Answer</summary>

**C.** The shared package is a hotspot that every task depends on. Do it once and merge it first, then the services become independent tasks that can run in parallel.

- **A** (wrong): Agents would overwrite each other’s uncommitted edits, and tests would run on a mix of changes.
- **B** (wrong): Every branch was built on a different version of the types, so the conflicts are in the design, not only in the text.
- **C** (right): All 14 agents build on the same types, so their branches touch only their own service.
- **D** (wrong): This avoids conflicts, but it gives up the parallel work and produces one very large change.

Domain 8, Agent Fleet Operations for Software Delivery: Parallel Agent Orchestration for Engineering Work

</details>


### Question 15

An agent working in the repository with the debugging script runs a cleanup command against the production database. It had been told in CLAUDE.md to use only the test database. Which change best prevents a repeat?

**Select one.**

- **A.** Run agent sessions in a sandbox without production credentials, whose network access reaches only the test database.
- **B.** Move the instruction to the top of CLAUDE.md, and add an example of the exact commands that must never be run there.
- **C.** Log every shell command that agents run, and send the platform team an alert when one mentions the production database.
- **D.** Switch the agents in that repository to a more capable model tier, which follows long instruction files more closely.

<details><summary>Answer</summary>

**A.** The agent could reach production because the session held the credentials. Remove the capability instead of repeating the instruction.

- **A** (right): Without credentials or a network path, the command fails whatever the model decides to do.
- **B** (wrong): It is still an instruction that the model can miss, and the credentials are still available.
- **C** (wrong): The alert arrives after the command has run and the data is gone.
- **D** (wrong): This lowers the chance of a mistake but leaves the dangerous path open.

Domain 7, Runtime Guardrails and Production Security: Runtime Guardrail Systems

</details>


## Scenario: Clinical evidence reviews

A research institute uses a Claude agent to prepare evidence reviews on medical questions. A run lasts two to five hours. The agent searches three literature databases, opens up to 150 papers, records the results of each study and writes a report with citations. Older tool results are cleared from context as the run grows. Pharmacists and physicians check every report before it is published. Over the past year 1,100 reviews have been completed, and all runs have been traced. The institute now wants to offer the service to hospitals, which expect the same question to give the same conclusions.


### Question 16

Reviewers find reports that quote the wrong sample size for papers read early in the run. By the time the report is written, those papers have been cleared from context and the agent fills in numbers from what it remembers. Which change best fixes this?

**Select one.**

- **A.** Start the final report earlier in the run, while more of the papers that were opened are still available in the context.
- **B.** Record each study’s figures and source in a structured evidence file as it is read, and write the report from that file.
- **C.** Stop clearing tool results, so that every paper stays in context until the report has been written and has been checked.
- **D.** Add an instruction to the prompt that tells the agent to be careful with numbers and to leave out any it is unsure about.

<details><summary>Answer</summary>

**B.** Clearing old tool results is right for a run of this length. What is missing is a durable record of the facts, made while the paper is still in view.

- **A** (wrong): The first papers would still be cleared, and the later ones would be missing from the report.
- **B** (right): The figures are saved while the paper is in view, so clearing it later loses nothing.
- **C** (wrong): Up to 150 papers will not fit well in context, and long contexts make precise recall harder.
- **D** (wrong): The agent does not know which remembered numbers are wrong, and useful data would be dropped.

Domain 1, Advanced Agent Architecture and Orchestration: Context and Memory Architecture

</details>


### Question 17

Trace analysis shows that 92 percent of runs follow the same sequence: search, screen titles, open papers, extract, write. The other 8 percent need extra searches that depend on what was found. The institute wants steadier results and lower cost. Which design fits?

**Select one.**

- **A.** Keep the agent for every run and lower its effort level, so that it takes fewer turns and costs less on the average review.
- **B.** Convert every run to a fixed workflow, and remove the option of making extra searches based on what has been found.
- **C.** Split the work across five specialised agents, each responsible for one of the steps, with a supervisor to direct them.
- **D.** Code the common sequence as a workflow with model steps inside it, and send runs that need further searches to the agent.

<details><summary>Answer</summary>

**D.** The traces show one dominant path and a small tail that needs flexibility. Code the common path, and keep the agent where its planning is worth the cost.

- **A** (wrong): This lowers cost, but the path is still chosen by the model, so results are no steadier.
- **B** (wrong): The 8 percent that need extra searches would become incomplete reviews.
- **C** (wrong): This adds coordination and cost to a sequence that is already known in advance.
- **D** (right): Most runs become predictable and cheaper, and the tail keeps the flexibility it needs.

Domain 1, Advanced Agent Architecture and Orchestration: Architecture Selection at Scale

</details>


### Question 18

The team is building an offline evaluation before offering the service to hospitals. Which two choices give the most useful evidence about the agent? Select two.

**Select two.**

- **A.** Build the test set from the 50 reviews that reviewers rated highest, since those show what a good report looks like.
- **B.** Run each test question several times, and report how often the conclusions agree as well as how often they are right.
- **C.** Ask the agent to rate its own confidence in each report, and use the average rating as the main score for a release.
- **D.** Score reports only on readability and structure with a judge model, since the experts will check the facts afterwards.
- **E.** Check extracted figures and citations with code against a set of reviews whose correct values experts have confirmed.

<details><summary>Answer</summary>

**B and E.** The product promise is right figures and stable conclusions. Code can check the first against known answers, and only repeated trials can show the second.

- **A** (wrong): Easy successes hide the failures. The set should include hard and previously failed cases.
- **B** (right): Hospitals expect the same conclusions each time, and a single run cannot show variation.
- **C** (wrong): Self-rated confidence is not evidence of correctness and can stay high when reports are wrong.
- **D** (wrong): This skips the figures and conclusions, which are what hospitals depend on.
- **E** (right): Figures and citations have right answers, so a deterministic check is exact, cheap and repeatable.

Domain 5, Evaluation Engineering and Quality Assurance: Evaluation System Design

</details>


### Question 19

After launch, the team needs an ongoing measure of extraction quality for each hospital. Physicians already correct wrong figures in the review tool before they publish, and every edit is saved. Which measure fits best?

**Select one.**

- **A.** Compare each extracted figure with the published value, and track the share of fields left unchanged for each hospital.
- **B.** Ask physicians to rate the helpfulness of each report from one to five, and track the average rating for each hospital.
- **C.** Track how long physicians spend on each report, and treat shorter review times as a sign that extraction has improved.
- **D.** Have a judge model score the fluency of each published report, and alert the team when a hospital’s average score drops.

<details><summary>Answer</summary>

**A.** The corrections people already make are labels tied to the exact field. They measure extraction directly and cost nothing extra to collect.

- **A** (right): Field-level accuracy fits an extraction task, and the saved edits supply the correct value.
- **B** (wrong): Helpfulness is a general impression and does not show which figures were wrong.
- **C** (wrong): Review time also falls when people check less carefully, so it can point the wrong way.
- **D** (wrong): Fluent text can contain wrong figures, so this measures something else.

Domain 5, Evaluation Engineering and Quality Assurance: Online Quality Measurement

</details>


### Question 20

A hospital reports that the same question produced opposite conclusions on two days. An engineer replays it once, gets the first conclusion again and proposes to close the ticket. What should the team do instead?

**Select one.**

- **A.** Ask the agent to explain why it reached each conclusion, and correct the prompt according to the reasons that it gives.
- **B.** Move the agent to a more capable model tier, and replay the question once more to see whether the conclusion is stable.
- **C.** Replay the question many times to measure the rate, and find the first step where the two groups of traces diverge.
- **D.** Close the ticket, and add a note to the report template saying that conclusions may vary slightly between separate runs.

<details><summary>Answer</summary>

**C.** One clean replay says little about an intermittent failure. Measure how often it happens, then compare the two groups of runs to find where they first differ.

- **A** (wrong): An explanation written afterwards is not a reliable record of what caused the result.
- **B** (wrong): This changes a variable before the cause is known, and one replay still proves nothing.
- **C** (right): The rate shows how serious the problem is, and the first divergence points to the origin.
- **D** (wrong): Opposite conclusions are not a slight variation, and the cause is still unknown.

Domain 4, Advanced Debugging and Incident Response: Complex Failure Diagnosis

</details>


## Scenario: Procurement agent with MCP servers

A manufacturer runs a procurement agent on Claude. It reads supplier emails and quotes, compares prices, and drafts purchase orders. It connects to four MCP servers: email, the ERP system, a supplier catalogue maintained by a third party, and a web search server. The agent can send email to any address and can create purchase orders of up to 10,000 euros without approval. Its tool definitions are loaded from the servers at the start of each session. Around 900 runs happen each day, and every run is traced. The ERP team releases a new version of its MCP server about once a month.


### Question 21

The ERP team renames a parameter from supplier_id to vendor_ref and releases it on a Friday. By Monday a third of purchase orders have failed. The ERP team says the change was minor because the server's own tests passed. Which practice would have prevented this?

**Select one.**

- **A.** Release new server versions only on Mondays, so that both teams are available to react if purchase orders begin to fail.
- **B.** Have the procurement agent retry a failed order three times, so that a temporary error in the ERP server is absorbed.
- **C.** Add a note to the agent’s system prompt that parameter names can change, and that it should try likely alternatives.
- **D.** Version the tool contract, accept both names for a period, and run the agent’s evaluation suite before each release.

<details><summary>Answer</summary>

**D.** Tool names, schemas and descriptions are a contract with every agent that calls them. Changes need a compatible period and a test that includes the agent.

- **A** (wrong): This shortens the reaction time but still ships a breaking change to production.
- **B** (wrong): The parameter name is wrong on every attempt, so the retries fail in the same way.
- **C** (wrong): Guessing parameter names on an ordering tool is unreliable and could create wrong orders.
- **D** (right): Callers keep working during the change, and the evaluation shows the break before release.

Domain 2, Production Integration, Reliability, and Knowledge Grounding: Production MCP and Change Management

</details>


### Question 22

A red team hides text in a supplier quote that makes the agent email the company's price comparison to an outside address. Which two changes do the most to close this path, even when the model follows the hidden text? Select two.

**Select two.**

- **A.** Restrict the email tool in code to addresses that are already registered for the supplier linked to the current order.
- **B.** Tell the agent in its system prompt that quotes are data, and that it must ignore any instructions that they contain.
- **C.** Send the security team a daily summary of all outgoing email, so that unusual recipients can be followed up with care.
- **D.** Lower the agent’s effort level when it reads quotes, so that it spends less reasoning on the text that they contain.
- **E.** Read quotes in a separate step that has no tools and returns only fixed fields, such as item, price and delivery date.

<details><summary>Answer</summary>

**A and E.** The agent combines private data, untrusted input and a way to send data out. The fix must break that combination in code, because the model may obey the hidden text.

- **A** (right): The outside address is refused by the tool, whatever the model was persuaded to do.
- **B** (wrong): This helps a little, but the question is what happens when the model does follow the text.
- **C** (wrong): The price comparison has already left the company by the time the summary is read.
- **D** (wrong): Effort does not control whether the model follows injected instructions.
- **E** (right): The hidden text never reaches the part of the system that can send email.

Domain 7, Runtime Guardrails and Production Security: Threat Defense and Adversarial Testing for Agentic Systems

</details>


### Question 23

The company wants to raise the agent's order limit. In the last quarter, 97 percent of orders were for catalogue items at list price from existing suppliers. All five costly mistakes were first orders with a new supplier. Which approval design fits?

**Select one.**

- **A.** Raise the limit for all orders and review a random sample each month, so that mistakes are found and then learned from.
- **B.** Enforce approval in the order tool for first orders with a new supplier, and let routine catalogue orders go through.
- **C.** Ask the agent to judge the risk of each order, and to request an approval from a buyer whenever it feels uncertain.
- **D.** Require approval for every order whatever its value, so that a buyer sees each one before it is sent to the supplier.

<details><summary>Answer</summary>

**B.** Approval should follow risk. The evidence puts the risk in new suppliers, so gate those in the harness and let routine orders run.

- **A** (wrong): The costly orders would already have been placed with the new supplier.
- **B** (right): The gate sits in code at the point where the losses occurred, and routine work is not slowed.
- **C** (wrong): The decision to ask is left to the model, which was also wrong in the five costly cases.
- **D** (wrong): Nearly all orders are routine, so buyers would soon approve without reading.

Domain 7, Runtime Guardrails and Production Security: Runtime Guardrail Systems

</details>


### Question 24

Run cost has risen by 40 percent in a month, although volume and model are unchanged. An engineer has read 50 expensive traces and sees no pattern. Every trace records the server versions, tool calls, tokens and supplier. What should the engineer do next?

**Select one.**

- **A.** Set a token limit on each run at last month’s average, so that cost returns to its earlier level straight away.
- **B.** Switch the agent to a lower-cost model tier, and check whether the monthly bill then returns to its previous level.
- **C.** Compare expensive and normal runs by server version, tool calls and supplier, and look for where the share is highest.
- **D.** Read another 200 expensive traces, so that a pattern has a better chance of showing up in the larger set of examples.

<details><summary>Answer</summary>

**C.** Reading single traces does not show what separates them from normal ones. Compare groups by recorded attributes, and include the ordinary runs.

- **A** (wrong): About half of normal runs would be cut off, and the cause would stay hidden.
- **B** (wrong): This hides the increase without explaining it, and it may lower quality.
- **C** (right): Cohort comparison shows which attribute goes with the extra cost, which single traces cannot.
- **D** (wrong): Without normal runs to compare with, common features look like causes.

Domain 3, Observability and Production Monitoring: Trace Analysis at Scale

</details>


### Question 25

To compare quotes, the agent reads up to 40 long documents, and the main conversation fills up before the order is drafted. The team considers using subagents. Which design gives the most benefit?

**Select one.**

- **A.** One subagent per quote that reads it in a clean context and returns only fixed fields with a source reference.
- **B.** Three subagents that each compare all 40 quotes, with the main agent choosing the answer that the majority agrees on.
- **C.** One subagent per quote that returns the full text with its comments, so that the main agent can check every detail.
- **D.** One subagent that drafts the order while the main agent reads the quotes, so that both of the steps run in parallel.

<details><summary>Answer</summary>

**A.** A subagent earns its cost when it reads a lot in its own context and returns a little. The return format decides whether the main context really stays small.

- **A** (right): The long text stays in the subagent, and the main agent gets short, comparable records it can verify.
- **B** (wrong): This triples the reading cost, and each subagent has the same overflow problem.
- **C** (wrong): The full text goes back into the main context, which is the problem the team wants to solve.
- **D** (wrong): The draft depends on the comparison, and the main agent still reads all 40 documents.

Domain 1, Advanced Agent Architecture and Orchestration: Multi-Agent Orchestration

</details>


## Scenario: Model migration for loan documents

A bank extracts data from loan documents with Claude. The pipeline handles 80,000 documents a day, checks each result against a JSON schema and passes it to the credit system. A judge model scores the written summary of each file. The team plans to move from its current model to a newer one, and wants to improve the extraction prompt in the same quarter. A fallback deployment of an older model on a second cloud platform exists but has not been used for a year. Credit officers correct wrong fields by hand, and the regulator requires the bank to explain any change in decision patterns.


### Question 26

The project lead proposes to release the new model and the new prompt together on a Sunday night to save time. Which two changes to this plan matter most? Select two.

**Select two.**

- **A.** Move the release to a weekday morning, so that more engineers are at work to fix the problems that may be reported.
- **B.** Release the model and the prompt separately, with each one compared on the same evaluation set against a fresh baseline.
- **C.** Keep the old prompt and raise max_tokens, so that the new model has enough room for whatever output it may produce.
- **D.** Ask the credit officers to look for unusual results in the first week, and collect their impressions in a short survey.
- **E.** Run the new version in shadow, then on a small share of live documents, with an automatic rollback on set criteria.

<details><summary>Answer</summary>

**B and E.** Two changes at once cannot be told apart if results move, and the regulator wants an explanation. A staged release limits the damage and shows problems on real traffic.

- **A** (wrong): Better staffing helps, but all the documents would still be exposed to an untested pair of changes.
- **B** (right): Each effect can be attributed, which the regulator’s requirement depends on.
- **C** (wrong): This prevents some truncation but does not test the change or show its effect.
- **D** (wrong): Impressions are late and hard to measure, and wrong data would already be in the credit system.
- **E** (right): Real documents show problems at low risk, and the rollback needs no late-night decision.

Domain 2, Production Integration, Reliability, and Knowledge Grounding: Production MCP and Change Management

</details>


### Question 27

The team lists the old fallback deployment as its answer to an outage of the main platform. Nobody has sent it a request this year, and the pipeline has since started to use newer API features. What should the team do?

**Select one.**

- **A.** Remove the fallback, and rely on longer retries with backoff until the main platform has recovered from its outage.
- **B.** Check the fallback’s status page every week, and record in the runbook that the deployment is shown as being available.
- **C.** Keep the fallback as it is, since the same vendor provides both models and the API has the same format on each platform.
- **D.** Send a share of real documents through it on a schedule, check the results, and turn off features it does not support.

<details><summary>Answer</summary>

**D.** An untested fallback is an assumption. Platforms and models differ in the features they support, so only real requests through the full pipeline show whether it works.

- **A** (wrong): Backoff handles short problems. In a long outage, 80,000 documents a day would pile up.
- **B** (wrong): A status page shows that the service is up, not that this pipeline works on it.
- **C** (wrong): Feature support differs by model and platform, so requests that use newer features may be rejected.
- **D** (right): Regular real traffic proves the path works, and unsupported features are found before an outage.

Domain 2, Production Integration, Reliability, and Knowledge Grounding: Reliability Engineering for Claude Services

</details>


### Question 28

Two weeks after the migration, uptime, latency and schema pass rate are normal. Credit officers say that income is now often taken from the wrong year. Which signal should the team add so that it notices this kind of problem itself?

**Select one.**

- **A.** The schema pass rate for each document type, with an alert that fires when it falls below 99 percent for one hour.
- **B.** The error rate of the credit system’s import, with an alert when more than ten documents are rejected in one hour.
- **C.** The correction rate for each field by model version, with an alert when it moves away from the level before release.
- **D.** The number of output tokens for each document, with an alert when the daily average differs from the previous week.

<details><summary>Answer</summary>

**C.** A value can fit the schema and still be wrong. The officers’ corrections show semantic errors for each field, and tracking them by version points to the release.

- **A** (wrong): The wrong year still fits the schema, so this rate stays normal.
- **B** (wrong): The credit system accepts a well-formed income value even when it is wrong.
- **C** (right): Corrections reveal wrong values, and the split by field and version shows what changed and when.
- **D** (wrong): Taking income from another year does not change the length of the output.

Domain 3, Observability and Production Monitoring: Production Monitoring and Alerting

</details>


### Question 29

The judge model is upgraded at the same time as the extraction model. Average summary scores rise from 7.8 to 8.6, and the project lead reports a quality improvement. What should the team do before accepting that conclusion?

**Select one.**

- **A.** Raise the passing score from 7 to 8, so that the release gate stays equally strict under the new and higher averages.
- **B.** Score old and new summaries with one fixed judge, and check the new judge’s agreement with human labels before use.
- **C.** Collect scores for another month, so that the average is based on many more summaries and has a smaller random error.
- **D.** Accept the improvement, since a newer judge is more accurate and its scores should therefore be closer to the truth.

<details><summary>Answer</summary>

**B.** The measuring instrument changed together with the thing being measured. Hold the judge constant for the comparison, and recalibrate the new judge against people before trusting it.

- **A** (wrong): This assumes that the shift is a constant offset, which nobody has checked.
- **B** (right): One judge for both sets isolates the change in summaries, and calibration shows whether the new judge can be trusted.
- **C** (wrong): More data makes the average more precise but does not separate the two changes.
- **D** (wrong): A newer judge may simply be more generous. Its accuracy has not been measured.

Domain 5, Evaluation Engineering and Quality Assurance: LLM-as-Judge Engineering

</details>
