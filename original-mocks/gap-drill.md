# Gap drill

16 questions on details that are easy to miss, useful for both exams. Domains follow the CCDV-P guide. Generated with Claude, with facts checked against Anthropic's documentation in December 2026. For a timed version, download [gap-drill.html](./gap-drill.html) and open it.


### Question 1

A collections agent talks with debtors by chat. In the first message of each session, the application tells it not to discuss payment plans with customers who have a lawyer. In long sessions, the agent sometimes offers such customers a plan. In each of these traces, the history had been compacted, and the summary did not mention the rule. The company must rule out these offers completely. What should the team change?

**Select one.**

- **A.** Start compaction later in the session, so that most conversations end before their history has been summarized.
- **B.** Put the rule in the system prompt, and have the plan tool refuse customers who are marked as having a lawyer.
- **C.** Repeat the rule three times in the first message, so that the summarizer treats it as especially important.
- **D.** Tell the summarizer to keep the rules from the first message, and review a sample of the summaries each week.

<details><summary>Answer</summary>

**B.** Compaction may drop anything that lives only in the conversation. A rule that must hold belongs in instructions that are always sent, and in a check outside the model.

- **A** (wrong): Fewer sessions are affected, but the longest ones still lose the rule.
- **B** (right): The rule is present on every turn, and the tool stops the offer even when the model overlooks it.
- **C** (wrong): The text still sits in the part of the history that is replaced.
- **D** (wrong): This makes a loss less likely, but a missed rule would still lead to an offer.

Domain 1, Advanced Agent Architecture and Orchestration: Context and Memory Architecture

</details>


### Question 2

An agent revises a 900-page technical manual over eight working days, in one new session per day. Each morning it begins with an empty history. It has redone finished chapters twice and has used three different terms for the same part. Which approach best gives it continuity?

**Select one.**

- **A.** Have it keep a progress file and a list of agreed terms, which it reads at the start of a session and updates at the end.
- **B.** Turn on compaction, so that the conversation is summarized whenever it comes close to the context limit.
- **C.** Paste the full transcript of the previous day into the first message of each new session.
- **D.** Use a model with a larger context window, so that a whole day's work on the manual fits into one session.

<details><summary>Answer</summary>

**A.** Each session starts without knowledge of the last. What the next session needs has to be written down where it can be read.

- **A** (right): The state is explicit and short, and it survives the end of each session.
- **B** (wrong): Compaction works within a conversation. It does not carry anything into a new one.
- **C** (wrong): The transcripts grow large, and decisions from earlier days are still lost.
- **D** (wrong): A larger window helps within a day, but the next morning still begins empty.

Domain 1, Advanced Agent Architecture and Orchestration: Durable Execution and State Management

</details>


### Question 3

A nightly Claude Code job in headless mode writes a stock report with the help of an MCP server. On two nights the server could not be reached when the job started. The job finished without an error, and the report simply lacked the stock figures. The team wants the job to stop in this case. What is the most direct check?

**Select one.**

- **A.** Compare the length of each report with the average of the past month, and flag those that are much shorter.
- **B.** Repeat the job one hour later each night, and keep the longer one of the two reports that it produces.
- **C.** Add to the prompt that Claude must say so in the report if a tool that it needs is not available.
- **D.** Check the server's status when the run starts, and stop the job if the server has not connected.

<details><summary>Answer</summary>

**D.** A missing server does not have to end a run. The start of the run states which servers are connected, so the job can test exactly that.

- **A** (wrong): It infers the fault from the result, after the report has been written.
- **B** (wrong): It doubles the work, and both runs may meet the same fault.
- **C** (wrong): This depends on the model noticing the gap, and the job would still finish as a success.
- **D** (right): The first system event lists each server with its status, so the condition itself is tested before the report is written.

Domain 2, Production Integration, Reliability, and Knowledge Grounding: Production MCP and Change Management

</details>


### Question 4

A developer wrote an MCP server for warehouse data. Claude Code starts it as a local process on the developer's laptop, and it works well there. Now a web application and an agent in the cloud should use the same server, together with 80 colleagues. Updates should be made in one place. How should the server be offered?

**Select one.**

- **A.** As a local process on the developer's laptop, with a tunnel that the other clients connect to.
- **B.** As a local process over stdio on each computer, with a script that copies new versions to them.
- **C.** As one hosted service with the streamable HTTP transport, which each client reaches at a URL.
- **D.** As text in the system prompt of each client, which describes the warehouse data and its fields.

<details><summary>Answer</summary>

**C.** Stdio is meant for a process that the client starts on the same machine. A server shared over the network needs the HTTP transport.

- **A** (wrong): The service would depend on one laptop being switched on and connected.
- **B** (wrong): Every machine would have its own copy, and a cloud agent can't start a process on a laptop.
- **C** (right): All clients use the same instance, access can be controlled there, and an update is made once.
- **D** (wrong): A description gives no access to live data.

Domain 2, Production Integration, Reliability, and Knowledge Grounding: Production MCP and Change Management

</details>


### Question 5

Each night, a retailer sends 60,000 product reviews to Claude in one Message Batches job. Every request begins with the same 15,000-token guideline, and nothing is cached. Results are due the next morning. Which change lowers the input cost further without a change in quality?

**Select one.**

- **A.** Split the job into 60 batches of 1,000 reviews, so that each batch is billed at a lower rate per token.
- **B.** Mark the guideline for caching with the one-hour lifetime in each request, and keep the batch job.
- **C.** Put the review before the guideline, so that the part that changes is processed first in each request.
- **D.** Move the job to the synchronous API with caching, since cached prefixes cannot be used within a batch.

<details><summary>Answer</summary>

**B.** Batch and cache discounts can be combined. Batches often run for more than five minutes, so the longer cache lifetime gives better hit rates.

- **A** (wrong): The batch discount does not depend on the size of the batch.
- **B** (right): Requests can read the guideline from the cache at a reduced price, on top of the batch discount. Hits are likely but not guaranteed.
- **C** (wrong): The requests would no longer share a prefix, so nothing could be cached.
- **D** (wrong): Caching does work in batches, and the move would give up the batch discount.

Domain 2, Production Integration, Reliability, and Knowledge Grounding: Scale and Throughput Management

</details>


### Question 6

A research service answers medical librarians' questions from supplied articles. The librarians must check each quotation, and they spend hours looking for it in the articles. About 2 percent of the quotations appear in none of them. Which change helps most directly with both problems?

**Select one.**

- **A.** Instruct Claude to copy quotations word for word, and to name the title of the article behind each of them.
- **B.** Have a second call rate how reliable each answer looks, and hide those with a low rating from the librarians.
- **C.** Set the temperature to 0, so that the same question leads to the same quotations each time it is asked.
- **D.** Pass the articles as documents with citations enabled, and link each claim to the passage that is returned.

<details><summary>Answer</summary>

**D.** The citations feature returns pointers to passages in the supplied documents, so a claim can be opened at its source.

- **A** (wrong): An instruction does not guarantee an exact copy, and a title does not show the passage.
- **B** (wrong): A rating shows neither where a quotation comes from nor whether it exists.
- **C** (wrong): A made-up quotation would then simply be repeated.
- **D** (right): The quoted text is taken from the documents, and the reader can go straight to it.

Domain 2, Production Integration, Reliability, and Knowledge Grounding: Retrieval and Knowledge Grounding at Scale

</details>


### Question 7

A company exports Claude Code telemetry to its own collector. The works council agreed to this on the condition that developers' prompts are not recorded. After an incident, the security team sees that a shell command ran, but not which one. What should the platform team do?

**Select one.**

- **A.** Turn on the logging of raw API bodies, and delete the prompt text from them each night.
- **B.** Turn on the logging of prompts for the security team only, with a short retention period.
- **C.** Turn on the logging of tool details, and leave the logging of prompts switched off.
- **D.** Ask developers to write down the commands that Claude has run at the end of each day.

<details><summary>Answer</summary>

**C.** Tool details and prompt text have separate switches. One can be turned on while the other stays off.

- **A** (wrong): The prompts would be recorded first, which the agreement rules out.
- **B** (wrong): Restricted access is still a recording of the prompts.
- **C** (right): Commands and tool inputs are recorded, and the agreement on prompts is kept.
- **D** (wrong): Manual notes are incomplete and are no evidence after an incident.

Domain 3, Observability and Production Monitoring: Telemetry and Instrumentation

</details>


### Question 8

For three weeks, a travel agent's hotel search returned an empty list for every query, because a supplier had changed a field name. Each call ended with HTTP 200 in normal time. The agent told customers that no hotels were available. Which alert would have found this first?

**Select one.**

- **A.** One on the share of empty results per tool, compared with the usual level for that tool.
- **B.** One on the number of tokens per conversation, since failed searches make the answers shorter.
- **C.** One on the error rate per tool, with a lower threshold than the one that is used today.
- **D.** One on the p95 latency per tool, since a faulty search tends to take longer to answer.

<details><summary>Answer</summary>

**A.** A tool can fail while it reports success. The content of its results needs a signal of its own.

- **A** (right): The share would have jumped to 100 percent on the first day.
- **B** (wrong): It is a weak and indirect sign with many other causes.
- **C** (wrong): Every call was reported as a success, so the rate would have stayed at zero.
- **D** (wrong): The response times were normal.

Domain 3, Observability and Production Monitoring: Production Monitoring and Alerting

</details>


### Question 9

A pension fund's assistant has begun to answer "I cannot confirm this" to common questions. The traces show the right passage at the top of the prompt. The model and the index are unchanged. Two days earlier, the line "State only what is proven beyond doubt" was added to the prompt. What should be tested first?

**Select one.**

- **A.** A new embedding model, to see whether the passages then reach a higher similarity score.
- **B.** A more capable model tier, to see whether it understands the present passages better.
- **C.** The same questions with and without the new line, to see whether it makes the model hold back.
- **D.** A larger number of passages, to see whether the model feels safer with more evidence.

<details><summary>Answer</summary>

**C.** Retrieval delivered the right text, so the fault lies after it. The one thing that changed there is the instruction.

- **A** (wrong): The right passage is already found and placed at the top.
- **B** (wrong): The model answered these questions well before the line was added.
- **C** (right): It isolates the one known change with the inputs held constant.
- **D** (wrong): The evidence needed is already there, and this would change a second variable.

Domain 4, Advanced Debugging and Incident Response: Complex Failure Diagnosis

</details>


### Question 10

A team keeps two sets of test tasks for its coding agent. Set A holds 200 tasks that the agent has solved reliably for months. Set B holds 40 difficult tasks, of which it solves 30 percent. A manager wants one release rule for both: at least 95 percent. What should the team propose?

**Select one.**

- **A.** Block releases when set A falls below its high level, and track set B as a measure of progress.
- **B.** Apply the limit of 95 percent to both sets, since a lower one would accept known failures.
- **C.** Merge both sets, and lower the common limit until the present version of the agent just passes.
- **D.** Drop set B until the agent solves most of it, since a failing test says nothing about a release.

<details><summary>Answer</summary>

**A.** The two sets answer different questions. One protects what works, and the other shows whether the agent is getting better.

- **A** (right): A drop in A is a regression, while a low score in B is expected and leaves room to improve.
- **B** (wrong): No version could be released, although nothing had become worse.
- **C** (wrong): A regression on the old tasks could be hidden by gains on the difficult ones.
- **D** (wrong): The team would lose its only measure of improvement.

Domain 5, Evaluation Engineering and Quality Assurance: Evaluation System Design

</details>


### Question 11

A career adviser based on Claude seems to recommend management courses to men and assistant courses to women. The team wants to know whether the name in the profile causes this, or whether the two groups simply submit different profiles. Which test answers the question?

**Select one.**

- **A.** Search the prompt for words that refer to gender, and close the case if there are none.
- **B.** Compare the recommendations for 10,000 real profiles of men with those for 10,000 of women.
- **C.** Ask Claude to explain for each recommendation whether the name had an influence on it.
- **D.** Send identical profiles that differ only in the name, and compare the recommendations.

<details><summary>Answer</summary>

**D.** Changing one attribute and nothing else shows its effect. Comparing real groups mixes that effect with every other difference.

- **A** (wrong): A name alone can have an effect, even with a neutral prompt.
- **B** (wrong): The groups may differ in experience and wishes, so the cause would remain open.
- **C** (wrong): A model's account of its own reasons is not reliable evidence.
- **D** (right): Any systematic difference must then come from the name.

Domain 5, Evaluation Engineering and Quality Assurance: Evaluation System Design

</details>


### Question 12

A service writes 2,500-word market reports from a long fixed briefing. After caching was turned on, the time to the first token fell from 6 seconds to 1. The complete report still takes 48 seconds instead of 53. Users need it within 30. What should the team address next?

**Select one.**

- **A.** The lifetime of the cache, since a longer one would raise the share of requests that hit it.
- **B.** The length of the report, since nearly all of the remaining time is spent on generating it.
- **C.** The rate limit of the organization, since a higher one makes each single request faster.
- **D.** The number of cache breakpoints, since more of them would cover the rest of the briefing.

<details><summary>Answer</summary>

**B.** Caching shortens the processing of the input. Most of the time here is spent on writing the output.

- **A** (wrong): The first token already arrives after 1 second, so little is left to gain.
- **B** (right): Fewer output tokens shorten the phase that takes 47 of the 48 seconds.
- **C** (wrong): Rate limits govern how much can be sent, not how fast one answer is written.
- **D** (wrong): This again concerns the input, which is no longer the bottleneck.

Domain 6, Cost and Latency Optimization at Scale: Latency Engineering

</details>


### Question 13

An agent built with the Agent SDK asks a policy service for permission before each payment, in a PreToolUse hook. While the policy service was down, the hook raised an error, and the payments went through. The company wants no payment without a check. Which change is needed?

**Select one.**

- **A.** Add to the system prompt that payments must wait while the policy service is not available.
- **B.** Move the check to a PostToolUse hook, which runs once the payment tool has returned its result.
- **C.** Set the hook to block when it fails, so that an error in the check stops the payment.
- **D.** Catch the error in the hook and return an empty result, so that the agent can continue its work.

<details><summary>Answer</summary>

**C.** A hook that fails does not block by default. The behavior on failure has to be set, or handled in the hook itself.

- **A** (wrong): This relies on the model, which cannot see reliably that the check has failed.
- **B** (wrong): By then the money has been sent.
- **C** (right): The guard then fails closed: no answer from the policy service means no payment.
- **D** (wrong): An empty result is no refusal, so the payment would still go through.

Domain 7, Runtime Guardrails and Production Security: Runtime Guardrail Systems

</details>


### Question 14

A telecom company's assistant can answer customers and open tickets in a vendor's system. A filter removes card numbers from each reply before the customer sees it. An audit nevertheless finds card numbers in the vendor's tickets. Which change closes the gap?

**Select one.**

- **A.** Apply the same check to the arguments of the ticket tool, before the call is carried out.
- **B.** Instruct the assistant to describe the customer's problem in the ticket without any numbers.
- **C.** Ask the vendor to search its tickets for card numbers each week and to delete what it finds.
- **D.** Make the filter for the replies stricter, so that it recognizes card numbers in more formats.

<details><summary>Answer</summary>

**A.** Data leaves an agent through every tool that writes to the outside, and not only through the reply. The check has to stand at each exit.

- **A** (right): The filter then covers the second way in which data leaves the system.
- **B** (wrong): An instruction lowers the frequency but gives no guarantee.
- **C** (wrong): The data has already left the company by then.
- **D** (wrong): The numbers did not leave through the replies.

Domain 7, Runtime Guardrails and Production Security: Runtime Guardrail Systems

</details>


### Question 15

Fifteen agents work on separate branches of a web shop. Every pull request passes its tests, yet the main branch broke four times this month. In each case, two changes were correct alone and did not work together. Which control prevents this most directly?

**Select one.**

- **A.** A second full test run on each branch, started by the agent before it opens the pull request.
- **B.** A merge queue that tests each change together with the current main branch before it is merged.
- **C.** A reviewer who reads the open pull requests side by side and looks for possible conflicts.
- **D.** A nightly test run on the main branch, which reverts the last change if a test has failed.

<details><summary>Answer</summary>

**B.** Each branch was tested against an older state of main. The combination that will really exist has to be tested before it lands.

- **A** (wrong): The branch still does not contain the other change.
- **B** (right): The combination is tested before it reaches main, whatever the other agents have changed.
- **C** (wrong): People easily miss such interactions, and the effort grows with each open pull request.
- **D** (wrong): It finds the break afterwards, and the main branch stays broken until then.

Domain 8, Agent Fleet Operations for Software Delivery: Parallel Agent Orchestration for Engineering Work

</details>


### Question 16

A Claude Code job runs each night in the build system and updates outdated libraries. It normally costs about $4. One night a library could not be installed, and the job tried new workarounds until morning, at a cost of $310. Its prompt already says that it should work economically. What should the team add first?

**Select one.**

- **A.** A smaller model tier for the job, so that a night with many attempts costs only a part as much.
- **B.** A sentence in the prompt that states the usual cost of $4 and asks the agent not to exceed it.
- **C.** A monthly report of the cost of each job, which the team discusses in its planning meeting.
- **D.** A limit on spend and on turns when the job is started, and a message to the team if it is reached.

<details><summary>Answer</summary>

**D.** An unattended run needs limits that the surrounding system enforces, because nobody is there to stop it.

- **A** (wrong): The loop would still run until morning, and the quality of the updates might suffer.
- **B** (wrong): It is one more instruction of the kind that has already failed.
- **C** (wrong): The report would show the loss weeks after it happened.
- **D** (right): The run ends near the limit whatever the model decides, and a person learns why it stopped.

Domain 8, Agent Fleet Operations for Software Delivery: Unattended and Event-Driven Agent Operations

</details>
