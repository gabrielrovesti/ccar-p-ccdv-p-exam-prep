# CCAR-P form 2

70 scenario questions, 120 minutes. Generated with Claude from the official blueprint. Unofficial; not items from the real exam. For a timed version, download [ccar-p-form-2.html](./ccar-p-form-2.html) and open it.


### Question 1

A logistics company's agent prepares payments to carriers. Before each payment, a clerk sees a summary written by Claude and presses "Approve". In an audit, 11 approved payments went to a different account or had a different amount than the summary stated. In seven cases, the summary was wrong. In four, the carrier's account in the master data had changed between the approval and the payment, which can be two days later. The clerks had checked each summary carefully. Which two changes make the approval effective?

**Select two.**

- **A.** Shorten the summary to amount, account and carrier, which directs the clerk's attention to the essential points.
- **B.** Show the clerk the amount and the account from the payment order itself, and not from a text by Claude.
- **C.** Have a second clerk check the same summary, and release the payment only if both of them have approved it.
- **D.** Tie the approval to exactly these values, and require a new one if a value has changed before the payment.
- **E.** Ask Claude to compare its summary with the payment, and to state how certain it is that the two agree.

<details><summary>Answer</summary>

**B, D.** An approval is worth something only if what was shown is what runs. Bind it to the exact parameters.

- **A** (wrong): A short summary can be just as wrong when it is written by the model.
- **B** (right): In seven cases, the clerk approved something other than what was carried out. The approval must refer to the actual parameters.
- **C** (wrong): Both would read the same wrong summary. Careful checking wasn't what was missing.
- **D** (right): In four cases, the data changed after the approval. The payment system can compare the values and stop.
- **E** (wrong): The model would check its own work, and its stated certainty isn't a control on a payment.

Domain 5, Governance, Safety, and Risk Management: Human-in-the-loop checkpoints

</details>


### Question 2

A shared-services team runs one internal assistant for facilities, travel, payroll questions and IT. It is connected to six MCP servers with 140 tools, and their definitions take up 62,000 tokens of every request. Logs show that each of the 140 tools is used every week, but that a conversation rarely needs more than three. The model picks a wrong but similar tool in 9% of calls. In a test with 15 definitions in context, this fell to 1%. Employees want to keep a single entry point. Which change should the team make?

**Select one.**

- **A.** Defer the tool definitions, and give the model a search tool that loads the few that match the current request.
- **B.** Remove the tools that are used least, until the definitions of the remaining ones fit into about 10,000 tokens.
- **C.** Build one assistant for each of the six servers, and let employees choose the one that suits their question.
- **D.** Cache the tool definitions, which reduces the price of the 62,000 tokens and the time for processing them.

<details><summary>Answer</summary>

**A.** If every tool is needed, but few at a time, load definitions on demand.

- **A** (right): All 140 tools stay available, and only a few definitions are in context at any time, which is the condition that brought the errors down.
- **B** (wrong): Every tool is used each week, so employees would lose functions they need.
- **C** (wrong): Each would see fewer tools, but the single entry point that employees want would be gone.
- **D** (wrong): The model would still choose among 140 definitions. The wrong calls would remain.

Domain 3, Integration: Least-privilege tool configuration

</details>


### Question 3

A chip designer wants Claude to diagnose failed nightly builds. The build runners sit in a closed network and already hold the source code, the compilers and the logs. Policy allows excerpts to be sent to Claude through an approved gateway, but complete repositories may not be copied to a vendor's environment. The task needs file reading, search and shell commands on the runner, takes a few minutes and keeps no state between builds. The team wants to write as little agent code as possible. Which runtime should it use?

**Select one.**

- **A.** Claude Managed Agents with a cloud environment, into which the pipeline uploads the repository after a failed build.
- **B.** A Messages API loop written by the team, with its own tools for reading files, searching and running commands.
- **C.** Claude Code in headless mode, started by the pipeline on the build runner with restricted permissions.
- **D.** A single Messages API call that receives the last 500 lines of the build log and returns a likely cause.

<details><summary>Answer</summary>

**C.** Match the runtime to where the data must stay and to the tools the task needs. Then count the code you would own.

- **A** (wrong): Uploading the repository to a vendor's environment is what the policy forbids.
- **B** (wrong): It would respect the policy, but the team would write and maintain tools that a finished harness already has.
- **C** (right): The file, search and shell tools are built in, it runs where the code already is, and a stateless job fits a pipeline step.
- **D** (wrong): It is simple, but it can't read the source or run commands, which the task requires.

Domain 1, Solution Design and Architecture: Deployment surface and agent runtime

</details>


### Question 4

A market-research agent has one planning step, about 30 lookups by a subagent, and one final synthesis. All of them run at high effort. A report takes 14 minutes, against a target of 8, and the trace shows that the lookups account for 9 of them, mostly thinking before simple searches. In a test on 60 reports, low effort for the lookups found the same facts in half the time. Low effort for the synthesis led to conclusions that reviewers rejected in 30% of cases, up from 5%. Which setting should the team choose?

**Select one.**

- **A.** High effort for all three steps, with a maximum of 15 lookups per report to reduce the time that they take.
- **B.** Low effort for the lookups, high effort for planning and synthesis, and a new measurement of the time.
- **C.** Low effort for all three steps, because this shortens the report the most and brings it well below the 8 minutes.
- **D.** Medium effort for all three steps, because this spreads the loss of quality and the gain in time evenly.

<details><summary>Answer</summary>

**B.** Set effort for each step by its measured effect, and spend it where the reasoning is.

- **A** (wrong): It saves time by dropping half of the research, although the lookups can be made faster without losing facts.
- **B** (right): The lookups lose nothing and save about 4.5 minutes, which leaves 9.5. The synthesis keeps the effort it needs, and the measurement shows what remains to be saved.
- **C** (wrong): The rejected conclusions would rise to 30%.
- **D** (wrong): The test doesn't cover medium effort, and it shows that the steps react differently. A uniform setting ignores that.

Domain 2, Claude Models, Prompting, and Context Engineering: Reasoning effort and context lifecycle

</details>


### Question 5

A sales team's assistant summarizes web pages about potential customers and has access to notes from the customer database. It has no tools for sending anything, and its answers are displayed in the browser as formatted text with images. In a security test, a web page contained hidden text that told the assistant to add an image to its answer, with an address that included the customer notes. The browser loaded the image, and the notes reached the tester's server. Salespeople need the notes and the web pages in the same answer. Which control reliably closes this path?

**Select one.**

- **A.** Have the interface load images only from the company's own servers, and show all other image addresses as text.
- **B.** Require the salesperson to confirm each web page before the assistant may read and summarize it.
- **C.** Instruct the assistant to treat text from web pages as information, and to ignore any commands that it contains.
- **D.** Remove hidden text from the web pages before they are passed on to the assistant for the summary.

<details><summary>Answer</summary>

**A.** Displaying output can send data too. Close the exits in the application, since injection can't be ruled out.

- **A** (right): The data left through the automatic loading of an image. The application closes this exit, whatever the model writes.
- **B** (wrong): The salesperson can't see hidden text, and would confirm a page that looks normal.
- **C** (wrong): It lowers the success rate, but one successful attempt is enough. The path itself would stay open.
- **D** (wrong): The same command can stand in visible text, where it can't be told apart from the content.

Domain 5, Governance, Safety, and Risk Management: Prompt injection surface and controls

</details>


### Question 6

An energy provider's agent processes batches of 300 meter corrections. Most are small and can be reversed. Corrections above $1,000 need approval by a team lead, and there are about four per batch. At present, the agent stops at each of these and waits. Team leads often answer hours later, and the other corrections miss the nightly billing run. Meter data can change while a correction is waiting. The approval above $1,000 is required by the auditors. Which design fits best?

**Select one.**

- **A.** Have the team lead approve the complete batch in advance, which allows the agent to run without a stop.
- **B.** Let the agent apply the four at once, and reverse them on the following day if the team lead rejects any of these corrections.
- **C.** Set the four aside with their details, continue with the rest, and check the meter data again when an approval arrives.
- **D.** Raise the threshold for approval until, on average, no more than one correction per batch has to wait.

<details><summary>Answer</summary>

**C.** A gate should hold the item and not the queue. Check again what may have changed during the wait.

- **A** (wrong): The team lead would approve corrections without knowing them, and the four large ones would not be examined.
- **B** (wrong): An approval that comes after the correction isn't the approval that the auditors require.
- **C** (right): The gate stays where it is required, small corrections reach the billing run, and the check prevents a decision on old data.
- **D** (wrong): The auditors require approval above $1,000.

Domain 5, Governance, Safety, and Risk Management: Human-in-the-loop checkpoints

</details>


### Question 7

A team wants to know whether a new prompt is at least 5 points better than the old one at extracting contract terms. It has 400 labeled contracts of very different kinds and a budget of 800 runs. A first test used 40 contracts, with 10 runs per contract and prompt. It ended at 84% for the new prompt and 80% for the old one, with a wide margin of uncertainty. The team noticed that repeated runs on the same contract almost always gave the same result, while results differed greatly from one contract to the next. How should the 800 runs be used?

**Select one.**

- **A.** On the 80 most difficult contracts with 5 runs for each prompt, because the prompts differ most on these.
- **B.** On 200 contracts for the new prompt and 200 other contracts for the old one, with two runs per contract.
- **C.** On the same 40 contracts with 10 runs per prompt again, which doubles the number of runs per contract to 20.
- **D.** On all 400 contracts with one run for each prompt, comparing the two results contract by contract.

<details><summary>Answer</summary>

**D.** Spend the budget where the variance is: more runs if a case fluctuates, more cases if the cases differ.

- **A** (wrong): The result would apply only to difficult contracts, and the 5 runs per contract would again be nearly identical.
- **B** (wrong): Contracts differ greatly, so two different groups would mix the effect of the prompt with that of the selection.
- **C** (wrong): Repeated runs almost never differ, so they add little. The uncertainty comes from having only 40 contracts.
- **D** (right): The variation lies between contracts, so more contracts reduce the uncertainty most. The comparison by contract removes their differences in difficulty.

Domain 4, Evaluation, Testing, and Optimization: Experimental design

</details>


### Question 8

A European clinic group plans a documentation assistant on its cloud provider's platform. Its contract with the patients' association contains three obligations. Patient data may be processed only in the EU. Every access by an administrator must be traceable for three years. If a patient requests deletion, the data must be gone from all systems within 30 days, with evidence. The assistant stores transcripts, a search index with embeddings, and evaluation sets taken from real cases. Which three controls evidence these obligations?

**Select three.**

- **A.** Encryption of transcripts, index and evaluation sets with a key that the clinic group manages itself.
- **B.** Model access through endpoints that process requests in EU regions only, with other endpoints blocked by a policy.
- **C.** Zero data retention for the model requests, recorded in an addendum to the contract with the provider.
- **D.** A register of each patient's data in transcripts, index and evaluation sets, and a deletion job that logs its result.
- **E.** A log of administrator access that can't be altered, stored apart from the system, with retention set to three years.

<details><summary>Answer</summary>

**B, D, E.** Assign a control to each obligation, and ask what evidence it produces. Remember copies in indexes and test sets.

- **A** (wrong): It protects the data, but it evidences none of the three obligations as described.
- **B** (right): It fixes the place of processing, and the policy with its log shows that no other route was open.
- **C** (wrong): It limits what the provider stores. It shows neither where data is processed nor that the clinic's own copies are deleted.
- **D** (right): Deletion has to reach the derived copies too. The register finds them, and the log supplies the evidence.
- **E** (right): It covers the second obligation, and administrators can't change the record of their own access.

Domain 5, Governance, Safety, and Risk Management: Architectural controls for compliance

</details>


### Question 9

A software house has drafted a service agreement for an order assistant: "The assistant is available 99.9% of the time and always gives the current stock level." Each answer needs a live query to the client's own warehouse system, which was available 99.0% of the time last year. There are no plans to change this system. Claude and the assistant's servers exceeded 99.9% together. The client says that a stock level up to 30 minutes old is acceptable if it is marked as such. How should the architect resolve the conflict?

**Select one.**

- **A.** Keep the wording, and add a second model provider that takes over when Claude is not available.
- **B.** Keep the wording, and have the assistant repeat a failed query until the warehouse system responds again.
- **C.** Keep a copy of the stock levels, renewed every few minutes, and promise 99.9% with levels up to 30 minutes old.
- **D.** Lower the availability to 99.9% of the time in which the servers of the assistant itself are in operation and reachable.

<details><summary>Answer</summary>

**C.** A chain is no more available than its weakest link. Remove the dependency or change the promise.

- **A** (wrong): Claude isn't the weak point. The warehouse system limits the availability to about 99.0%.
- **B** (wrong): The assistant would wait during a failure, and the promised availability would be missed.
- **C** (right): The answer no longer depends on the warehouse system at each moment, and the promise matches what the client accepts.
- **D** (wrong): It redefines the figure without helping the client, who would still get no answer for 1% of the time.

Domain 6, Stakeholder Communication and Lifecycle Management: Unsupportable commitments

</details>


### Question 10

A project team hands over an assistant for a county's social services to the operations department. The package contains the architecture, the alerts with their thresholds, instructions for changing model versions, and contact persons. The assistant searches an index of local regulations. The page about the index says: "Updated regularly from the regulations portal." In fact, a developer starts the update by hand each month from their own computer, with a personal login to the portal. The developer leaves in January. What is the most important addition to the package?

**Select one.**

- **A.** A documented update job with a service account and an owner, and a check that shows the age of the index.
- **B.** A training course for operations staff on the structure of the assistant and on how retrieval works.
- **C.** A description of the embedding model and the chunk size, with the reasons for which they were chosen.
- **D.** An alert that is sent when the response time of the search rises above the normal value for several minutes.

<details><summary>Answer</summary>

**A.** Look for the words that hide a person, such as "regularly". Ask who does it, with what access, and how a failure shows.

- **A** (right): The update depends on one person, a computer and a login that will disappear. This makes it operable and makes a failure visible.
- **B** (wrong): Knowledge of the principle doesn't replace the missing process and the missing access.
- **C** (wrong): It is useful for later changes, but operations could still not update the index in February.
- **D** (wrong): An outdated index responds just as fast. The alert wouldn't show that updates have stopped.

Domain 6, Stakeholder Communication and Lifecycle Management: Operational handoff completeness

</details>


### Question 11

A hotel group wants Claude to check room availability and create reservations. The functions are needed in four places: the Claude desktop app for sales staff, Claude Code for developers, a booking agent built with the Agent SDK, and the assistant of a tour operator that works with the group. Reservations must be made under the identity of the person or partner who asks. The reservation system has an internal REST API, which is changed several times a year. Three developers will maintain the connection. Which mechanism fits these conditions?

**Select one.**

- **A.** A remote MCP server in front of the REST API, which offers the functions as tools and signs in each user with OAuth.
- **B.** Tool definitions in each of the four applications, which call the REST API directly with their own credentials and error handling.
- **C.** A reservation agent that the four applications contact in natural language, and which then calls the REST API.
- **D.** A command-line tool that wraps the REST API and is installed on the computers of the staff and of the partner.

<details><summary>Answer</summary>

**A.** MCP pays off when several clients need the same functions. Put the changing API behind one server.

- **A** (right): One maintained interface serves all four clients, API changes stay behind it, and each call carries the user's own authorization.
- **B** (wrong): Each change of the API would have to be made in four places, and the desktop app and a partner's assistant aren't the group's code.
- **C** (wrong): It adds a model call and a source of error to two simple functions, and four integrations would still be needed.
- **D** (wrong): It suits developers in a terminal. Sales staff in the desktop app and a partner's hosted assistant couldn't readily use it.

Domain 3, Integration: Connection mechanism selection

</details>


### Question 12

A dental insurer has Claude mark incoming letters as "urgent" or "normal". Urgent letters, about 2% of the total, must be read by a specialist on the same day, because a delay can harm a patient. The specialists can read at most 5% of all letters on one day. The team wants to decide whether a new prompt may replace the old one. It has 10,000 letters from last year, each with a label that two specialists agreed on. Which two measurements should decide the release?

**Select two.**

- **A.** The share of letters for which the new and the old prompt give the same label, as a sign of stable behavior.
- **B.** The specialists' rating of how convincing the reasons are that the new prompt gives for its label.
- **C.** The share of all letters that the new prompt marks as urgent, compared with the 5% that specialists can read.
- **D.** The share of all letters that receive the right label, compared with the share that the old prompt reaches on the same letters.
- **E.** The share of the truly urgent letters that the new prompt marks as urgent, measured on all of the urgent letters in the set.

<details><summary>Answer</summary>

**C, E.** Derive the metric from the harm and the capacity in the process. Overall accuracy hides a rare class.

- **A** (wrong): The old prompt isn't the standard. Agreement would also count shared mistakes.
- **B** (wrong): A convincing reason can accompany a wrong label. The decision depends on the label.
- **C** (right): If too many letters are marked, specialists can't read them the same day, and the truly urgent ones wait as well.
- **D** (wrong): A prompt that marks every letter as normal would reach 98% and miss all of the urgent ones.
- **E** (right): A missed urgent letter is the harm that the process must prevent. The set contains about 200, enough for a useful figure.

Domain 4, Evaluation, Testing, and Optimization: Deriving evaluations from business processes

</details>


### Question 13

A consulting firm created a Skill with its method for pricing proposals. When consultants name the Skill, the results are good. When they simply ask Claude to "work out a fee for this project", the Skill is not used, although it is installed and enabled. Its description reads "Helps with documents and numbers." The instructions inside the Skill are complete and were approved by the pricing team. Consultants work in many client projects and do not want to change their habits. Which change should the firm make first?

**Select one.**

- **A.** Copy the pricing method into the project instructions of each client project, where Claude reads it at the start.
- **B.** Expand the instructions inside the Skill with more worked examples of fees for projects of different sizes.
- **C.** Send consultants a short guide that explains when they should mention the pricing Skill by its name.
- **D.** Rewrite the description to say what the Skill does and for which requests, such as fees and quotes.

<details><summary>Answer</summary>

**D.** The description is the trigger of a Skill. State what it does and when to use it, in the words that users choose.

- **A** (wrong): The method would load in conversations that don't need it, and the copies would drift apart.
- **B** (wrong): The instructions work well once the Skill is used. They aren't read until it has been selected.
- **C** (wrong): It depends on changing the consultants' habits, and it leaves the actual fault in place.
- **D** (right): Claude decides from the description whether a Skill is relevant. The present one matches no particular request.

Domain 2, Claude Models, Prompting, and Context Engineering: Cache breakpoints and reusable packaging

</details>


### Question 14

A software provider lets Claude agents make routine changes on their own. An agent creates a branch, writes the change, runs the tests and merges it under the account "build-agent" when an AI review agrees. After a fault in the billing module, the provider could trace each step in the logs, but nobody could say who had been responsible for the change, and no one on staff understood it. Management wants to keep the speed for changes to texts and tests. Which control restores human ownership?

**Select one.**

- **A.** More detailed logs, in which the agent records its considerations and the alternatives that it has rejected.
- **B.** For changes to product code, a named engineer who approves the merge and answers for the change afterwards.
- **C.** A second AI review by another model, which has to agree with the first one before a change is merged.
- **D.** A label on each commit that names the model version and the prompt with which the change was made.

<details><summary>Answer</summary>

**B.** Traceability shows what happened. Ownership needs a named person who agreed before it did.

- **A** (wrong): Each step could already be traced. A log doesn't make anyone responsible.
- **B** (right): It assigns ownership before the merge to a person who must understand the change. Texts and tests keep their speed.
- **C** (wrong): It may find more faults, but still no person would own the change.
- **D** (wrong): It shows where the code comes from, not who answers for it.

Domain 7, Developer Productivity and Operational Enablement: Accountability for AI-generated code

</details>


### Question 15

A benefits broker's assistant serves employees of 200 client companies. The identity service attaches a verified company ID to each request, and retrieval filters documents by that ID, which penetration tests confirmed. To cut cost, the team is adding an answer store: when a question matches an earlier one in wording, the stored answer is returned before retrieval runs. The store's key is the normalized question text. A load test shows a 38% hit rate and half the latency. Client contracts forbid disclosing one company's plan terms to another. Which statement best evaluates the design?

**Select one.**

- **A.** Retrieval becomes the weak point, because questions that miss the store will arrive in bursts that the index was not sized for.
- **B.** The answer store breaks isolation, because two companies' employees can share a key that lacks the verified company ID.
- **C.** The design is sound, because the company ID is verified at entry and retrieval has passed penetration tests with that filter.
- **D.** The model becomes the weak point, because it may blend plan terms from two companies when their documents use similar wording.

<details><summary>Answer</summary>

**B.** Re-check isolation whenever a component is added in front of an existing control. A cache needs the same identity in its key.

- **A** (wrong): Hits remove load from retrieval, and nothing in the load test points to a capacity problem. It also ignores the contract condition.
- **B** (right): An employee who asks "What is my deductible?" could receive the answer written for another company. The new component sits in front of the control that was tested.
- **C** (wrong): The filter is only applied when retrieval runs. A stored answer is returned before that.
- **D** (wrong): Retrieval already keeps other companies' documents out of the model's context.

Domain 1, Solution Design and Architecture: End-to-end architecture evaluation

</details>


### Question 16

A customs broker wants Claude to read tariff numbers from invoices. The draft contract with its largest client states: "The system extracts all tariff numbers without error." In a test on 2,000 invoices, 98.7% of the numbers were right, and a comparison with the official tariff list revealed most of the wrong ones. The client's actual concern is that no wrong number reaches the customs office. A clerk can check up to 5% of the numbers. Which wording should the architect propose?

**Select one.**

- **A.** "At least 98% of numbers are extracted correctly, and numbers that fail the list check are reviewed by a clerk."
- **B.** "The system extracts all tariff numbers without error once it uses the most capable model that is available."
- **C.** "At least 99.9% of numbers are extracted correctly, which is confirmed by a test on 2,000 invoices each year."
- **D.** "The system extracts tariff numbers as well as is technically possible, and the client accepts remaining errors."

<details><summary>Answer</summary>

**A.** Replace an absolute promise with a measured level and a control for what remains.

- **A** (right): It states a figure supported by the test and adds a control for the client's real concern, within the clerk's capacity.
- **B** (wrong): No model tier can support a promise of zero errors.
- **C** (wrong): The test reached 98.7%. The contract would be broken from the first day.
- **D** (wrong): It promises nothing that can be measured and ignores the client's concern.

Domain 6, Stakeholder Communication and Lifecycle Management: Unsupportable commitments

</details>


### Question 17

A data company's agent writes Python code and runs it in an isolated container. The code needs figures from the company's own statistics API, and the API token is passed to the container as an environment variable. The agent also reads public web pages. In a test, a page led the agent to write code that printed all environment variables into its answer. Outbound traffic from the container is already limited to the statistics API. The token is valid for a year and gives read access to all datasets. Which change removes the exposure of the token?

**Select one.**

- **A.** Instruct the agent to ignore commands in web pages and not to write code that reads environment variables.
- **B.** Issue a token that expires after one hour, and pass a new one to the container at the start of each run.
- **C.** Search the agent's answers for text that has the form of the token, and remove it before the answer is shown.
- **D.** Keep the token outside the container, in a proxy that adds it to requests on their way to the statistics API.

<details><summary>Answer</summary>

**D.** Assume that code an agent writes can read everything in its environment. Add credentials outside of it.

- **A** (wrong): The test has shown that page content can override what the agent is meant to do. The token would still be there to read.
- **B** (wrong): It shortens the period of misuse. The code can still read the token and reveal it.
- **C** (wrong): The code can encode or split the token, and a pattern would no longer find it.
- **D** (right): The code can use the API without ever holding the secret, so there is nothing for it to print.

Domain 3, Integration: Authentication and authorization posture

</details>


### Question 18

A property insurer can fund one productivity feature for its 1,000 adjusters, and leadership will judge it by adjuster time saved per day. In a four-week pilot, a report generator saved 20 minutes a day for those who used it, but it required a separate login, and 12% of adjusters were still using it in the last week. A field-completion feature inside the claims screen saved 6 minutes a day, and 90% were still using it. Both cost the same to run. Survey ratings favored the report generator. Which recommendation follows from the pilot?

**Select one.**

- **A.** Fund the report generator, whose saving per user is more than three times that of the field-completion feature.
- **B.** Fund neither feature until a longer pilot shows whether the use of both of them remains stable over a year.
- **C.** Fund the field-completion feature, whose saving across the whole group of adjusters was the larger of the two.
- **D.** Fund the report generator, whose survey ratings suggest that use will rise once adjusters are familiar with it.

<details><summary>Answer</summary>

**C.** Value is saving per use multiplied by actual use. A strong feature that few people use can lose to a modest one.

- **A** (wrong): 20 minutes for 12% of adjusters averages 2.4 minutes, less than half of what the other feature achieves.
- **B** (wrong): The pilot already gives a clear answer on the agreed metric. Waiting a year gives up the saving.
- **C** (right): 6 minutes for 90% averages 5.4 minutes per adjuster, against 2.4. Measured use counts, since leadership judges total time saved.
- **D** (wrong): Use after four weeks is a measurement, and the hoped-for rise is not. Ratings are not the metric that leadership chose.

Domain 1, Solution Design and Architecture: Value-based architectural decisions

</details>


### Question 19

A city offers a free translation service on its website, based on Claude and open to everyone without an account. Residents translate letters on any subject, including health, debts and police matters. The logs show that 30% of the requests do not ask for a translation at all: users have the service write essays or program code. This uses up the monthly budget by the third week. Which control best closes this path without affecting residents?

**Select one.**

- **A.** Require an account with proof of residence, which limits the use of the service to the people it is meant for.
- **B.** Shorten the maximum length of a request to 300 characters, which leaves too little room for longer tasks.
- **C.** Check with a small, fast model whether a request asks for a translation, and decline all others before the main call.
- **D.** Block requests that contain terms from a list of subjects, such as programming, school and literature.

<details><summary>Answer</summary>

**C.** Separate legitimate use from misuse by what distinguishes them. Here it is the task, not the topic.

- **A** (wrong): Residents value access without an account, and an account doesn't prevent essays and code.
- **B** (wrong): Letters are longer than this. A request for an essay fits into one sentence.
- **C** (right): It separates by purpose and not by subject, and unwanted requests cause hardly any cost.
- **D** (wrong): Residents may have a letter from a school translated. The subject doesn't show if a translation is wanted.

Domain 5, Governance, Safety, and Risk Management: Guardrail placement

</details>


### Question 20

A bank wants Claude to look for patterns in 80,000 complaint letters. Its data-protection rules forbid that customers' names and account numbers leave the bank's network. The analysis has to recognize when several letters come from the same customer, and the bank's staff must be able to return from a result to the customer. The letters are sent to Claude through a gateway that the bank operates. The data-protection officer wants a control that can be demonstrated. Which control meets the obligation and the purpose?

**Select one.**

- **A.** An instruction to Claude to disregard names and account numbers, and not to mention them in its results.
- **B.** Removal of all names and account numbers in the gateway, which leaves only the text of the complaint.
- **C.** Zero data retention with the provider, which ensures that names and account numbers are not stored after processing.
- **D.** Replacement of each customer's data in the gateway with the same code every time, with the key list kept in the bank.

<details><summary>Answer</summary>

**D.** Consistent pseudonyms keep the links in the data. Deletion loses them, and retention settings don't prevent a transfer.

- **A** (wrong): The names would already have been sent, and an instruction can't demonstrate anything to the officer.
- **B** (wrong): It meets the rule, but letters from the same customer couldn't be recognized, and there would be no way back.
- **C** (wrong): The data would still leave the network. The rule concerns the transfer, not the storage.
- **D** (right): Names don't leave the network, the same code connects a customer's letters, and the key list leads back. The gateway log shows it.

Domain 5, Governance, Safety, and Risk Management: Architectural controls for compliance

</details>


### Question 21

A monorepo holds 14 packages owned by 14 teams. Its root CLAUDE.md has grown to 1,100 lines, because each team adds its own conventions there. Developers report that Claude applies the mobile team's naming rules in the payments package and overlooks the payments team's own rules. Every team wants to keep maintaining its conventions, and about 40 lines apply to all packages. How should the instructions be organized?

**Select one.**

- **A.** Ask developers to name their package at the start of each session, so that Claude can disregard the other sections.
- **B.** Keep the 40 shared lines in the root file, and move each team's conventions into a CLAUDE.md file in its own package.
- **C.** Keep one root file, and put a table of contents at the top that tells Claude which section belongs to which package.
- **D.** Shorten the root file to 200 lines by keeping only the conventions that most of the teams have in common.

<details><summary>Answer</summary>

**B.** Put an instruction where it applies. Shared rules belong at the root, and local rules belong next to the code they govern.

- **A** (wrong): It depends on each developer remembering, and the irrelevant rules still fill the context.
- **B** (right): Files in subdirectories load when Claude works with files there, so each package gets its own rules plus the shared ones.
- **C** (wrong): All 1,100 lines would still be loaded in every session, and the rules would still compete.
- **D** (wrong): This removes conventions that single teams need, and they want to keep maintaining them.

Domain 7, Developer Productivity and Operational Enablement: Packaging and distributing Claude Code workflows

</details>


### Question 22

A university's writing tutor, based on Claude, comments on student essays. A Claude judge rates the comments from 1 to 10 with a rubric. The comments for students who write in a second language receive 6.1 on average, those for other students 7.8. The team suspects that the tutor treats the first group worse. Three teachers, who did not know the group, found the comments equally helpful for both. The rubric gives up to three points for "sophisticated language" in the comment, and the tutor uses simpler words when a student writes simply. What should the team do first?

**Select one.**

- **A.** Replace the point for language with one for how well the student can use the comment, and compare again with the teachers.
- **B.** Raise the scores of the first group by 1.7 points, which makes the results of both groups comparable.
- **C.** Add more essays by second-language students to the examples in the tutor's prompt, until the scores of the two groups are equal.
- **D.** Instruct the tutor to use the same sophisticated language in its comments for both groups of students.

<details><summary>Answer</summary>

**A.** Before you change the system, check the ruler. A gap that people don't see may come from the rubric.

- **A** (right): The difference arises in the measurement: the rubric rewards a style and not the help. The comparison shows if the correction works.
- **B** (wrong): It hides the difference without correcting the rubric, and could hide a real disadvantage later.
- **C** (wrong): It treats the tutor as the source, although the blind review found no difference in its comments.
- **D** (wrong): The score would rise, but students would receive comments that are harder to understand. The teachers found no fault with the tutor.

Domain 5, Governance, Safety, and Risk Management: Bias source identification

</details>


### Question 23

An insurer's legal department approves about 40 policy documents a day, and the backlog is growing. Drafting takes the product teams an hour per document, and 60 drafts a day reach the lawyers. A lawyer needs 45 minutes for a document, of which 30 go to finding the clauses that differ from the approved template. The sponsor's goal is more approved documents per day under a fixed budget that covers one of four proposals. Lawyers must continue to approve each document. Which proposal does most for the sponsor's goal?

**Select one.**

- **A.** A drafting assistant for the product teams that reduces the time for writing a policy document from an hour to 15 minutes.
- **B.** A classifier that sorts incoming drafts by urgency, which lets the lawyers start each day with the most important ones.
- **C.** A portal in which product teams can follow the status of a document and see its expected approval date.
- **D.** A comparison assistant that shows lawyers each deviation from the template, with the approved wording beside it.

<details><summary>Answer</summary>

**D.** Find the step that limits output. Speeding up anything in front of it adds to the queue.

- **A** (wrong): The lawyers already receive more drafts than they can approve. Faster drafting lengthens the backlog.
- **B** (wrong): Better order is useful, but the lawyers would still approve about 40 documents a day.
- **C** (wrong): It makes the backlog easier to live with. The number of approved documents stays at 40.
- **D** (right): Approval is the bottleneck, and 30 of its 45 minutes are spent on finding deviations. This is the step that limits the output.

Domain 1, Solution Design and Architecture: Value-based architectural decisions

</details>


### Question 24

A draft decision record proposes a Claude assistant that answers citizens' questions about building permits. The mayor's written condition is that no citizen may suffer a loss through a wrong answer without recourse. The record states: "Hallucinations are eliminated by retrieval. The assistant was chosen over a form-based system because it is more modern." In a test, 3% of the answers were wrong, half of them about deadlines. An official can confirm answers in writing within two days. Which two revisions does the record need?

**Select two.**

- **A.** Replace "more modern" with a longer list of the assistant's features, to support the choice more convincingly.
- **B.** State that the model's next version is expected to remove the remaining errors within the coming year.
- **C.** Describe how a citizen can have an answer confirmed in writing, which questions require it, and who bears a loss.
- **D.** Remove the test result from the record, and keep it in the technical documents for the development team.
- **E.** State the 3% error rate and its concentration in deadlines, in place of the claim that hallucinations are eliminated.

<details><summary>Answer</summary>

**C, E.** A decision record names the measured residual risk and who carries it. It doesn't argue the risk away.

- **A** (wrong): More features don't address the mayor's condition, and no trade-off becomes visible.
- **B** (wrong): It is again a certainty about model behavior that nobody can promise.
- **C** (right): It answers the mayor's condition directly: the residual risk receives a route and an owner.
- **D** (wrong): The person who decides would no longer see the residual risk.
- **E** (right): Retrieval reduces errors and doesn't eliminate them. The record must give the measured risk instead of a certainty.

Domain 6, Stakeholder Communication and Lifecycle Management: Architecture decision records

</details>


### Question 25

An engineering company's mobility team files work-visa applications for employees moving abroad. Filing deadlines are a fixed number of days before each permit expires. Support letters combine verified HR data with a description of the role. The company is legally liable for choosing the visa category, and an application cannot be withdrawn once submitted. Specialists spend most of their day copying passport and contract details into forms, and a trial extraction matched the source documents on 99.6% of fields, with mismatches flagged by a comparison check. Which three task assignments fit these conditions?

**Select three.**

- **A.** Claude drafts the support letters from HR data and the role description, and a specialist edits and signs them.
- **B.** A specialist chooses the visa category for each employee, using a summary of the relevant facts that Claude prepares.
- **C.** Claude submits an application once the form is complete and the comparison check shows no mismatched fields.
- **D.** Specialists continue to enter passport and contract details by hand, and Claude proofreads the completed forms.
- **E.** Application code calculates each filing deadline from the permit's expiry date and alerts the specialist in charge.

<details><summary>Answer</summary>

**A, B, E.** Sort the steps one by one: fixed rules to code, drafting and extraction to Claude, liable and irreversible choices to a person.

- **A** (right): Drafting from verified facts suits Claude, and the edit takes place before anything irreversible.
- **B** (right): The company is liable for this choice and can't reverse it after submission. Claude can still shorten the preparation.
- **C** (wrong): Submission can't be withdrawn. A complete form doesn't show that the category is right, and that is what the company is liable for.
- **D** (wrong): Manual entry is what consumes the specialists' day, and the trial extraction with its comparison check already handles it reliably.
- **E** (right): The deadline is a fixed rule on a known date. Code applies it exactly, at no model cost.

Domain 1, Solution Design and Architecture: Task delegation between Claude and humans

</details>


### Question 26

An appliance maker's service agent handles repairs. For warranty cases, it has to involve an insurer, which runs its own agent on another platform. The insurer's agent asks the customer questions, may wait days for photos and follows internal rules that the insurer will not disclose. The appliance maker needs only the status and the final decision, and must be able to continue the same case later. The insurer offers an interface for exchanges between agents, in which a case is opened, given an ID and followed until it is closed. Which connection should the architect choose?

**Select one.**

- **A.** A subagent in the appliance maker's own system, with a prompt that describes the insurer's process for warranty cases.
- **B.** Direct access to the insurer's claims database, which lets the service agent read the status and prepare the decision.
- **C.** An MCP tool that sends the case to the insurer, and which waits for the decision before it returns its result.
- **D.** A handoff to the insurer's agent under the case ID, with status messages and the decision returned to the service agent.

<details><summary>Answer</summary>

**D.** Use a tool for a function. Use an agent handoff if the other side has its own judgment, state and owner.

- **A** (wrong): The insurer doesn't disclose its rules, and it makes the decision itself. A copy would only be a guess.
- **B** (wrong): It exposes the insurer's data and skips its rules. The decision is the insurer's.
- **C** (wrong): A tool call that stays open for days isn't practical, and the customer's exchange with the insurer doesn't fit into a single result.
- **D** (right): The other side is an autonomous party with its own rules and state. The handoff keeps the case over days without either side opening its system.

Domain 3, Integration: Connection mechanism selection

</details>


### Question 27

A compliance agent researches companies on the web. Each of its roughly 20 fetches returns a full page of about 9,000 tokens, although the agent uses only a registration number, a date and a name from it. Every result stays in the conversation, which is sent again with each following request. Caching is on, and 90% of input tokens are read from the cache. Runs still fail near the end, because the context approaches its limit and early findings are overlooked. Now and then the agent has to go back to a page to check a detail. Which change addresses the problem?

**Select one.**

- **A.** Limit the agent to ten fetches per run, which keeps the conversation well below the limit of the context window.
- **B.** Have the fetch tool return the needed fields and a page reference, which a second tool can open.
- **C.** Move to a more capable model tier, which attends better to findings from the early part of a long conversation.
- **D.** Set a cache lifetime of one hour, which keeps the pages cheap to read for the entire duration of a long run.

<details><summary>Answer</summary>

**B.** Trim tool results where they are produced. Caching lowers the price of clutter without removing it.

- **A** (wrong): It halves the research. The task needs about 20 fetches.
- **B** (right): It removes about 180,000 tokens at the source. The reference keeps the occasional return to a page possible.
- **C** (wrong): It may overlook less, but the context would still fill up, and runs would still fail near the end.
- **D** (wrong): The pages are already read from the cache. Cached tokens cost less, but they take up the same space in the context.

Domain 2, Claude Models, Prompting, and Context Engineering: Context composition and token economics

</details>


### Question 28

A tax adviser's document assistant passes a release suite with four metrics: accuracy, support by the sources, refusal of forbidden requests, and response time. A new prompt version improved accuracy from 93% to 94% and stayed within the limits for the other three. Two weeks after its release, finance reported that the assistant's cost per document had risen from $0.04 to $0.13. The new prompt makes the model quote long passages before it answers. Which addition to the release suite would have shown this before the release?

**Select one.**

- **A.** The cost per document on the test set, with a limit that a new version may not exceed without approval.
- **B.** A second run of the four metrics on another day, to confirm that the results do not depend on chance.
- **C.** A stricter threshold for accuracy, which a new version has to exceed by at least three percentage points.
- **D.** A check of how well the passages that the assistant quotes support the statements in its answer.

<details><summary>Answer</summary>

**A.** Quality, latency, safety and cost are separate dimensions. A suite reports only what it measures.

- **A** (right): The token use of the new prompt could be measured in the test. Cost was the dimension that the suite lacked.
- **B** (wrong): The results were right. The relevant quantity wasn't among them.
- **C** (wrong): It might have stopped this version by chance, but it says nothing about cost.
- **D** (wrong): Support by the sources is already measured, and the version passed.

Domain 4, Evaluation, Testing, and Optimization: Evaluation coverage gaps

</details>


### Question 29

A tool manufacturer wants Claude to decide simple warranty claims. For the release test, the team plans to compare Claude's decisions with those of the clerks on 1,500 claims from last year. A colleague points out that clerks' decisions were changed in 22% of the claims that customers contested, and that the rules were clarified in a new handbook in January. For 400 of the claims, there is also a decision by the review board, which applied the new handbook to contested and uncontested claims alike. What should the team use as the reference?

**Select one.**

- **A.** The decisions of a more capable Claude model on the 1,500 claims, because it applies the rules consistently and without tiring.
- **B.** The clerks' decisions on uncontested claims, because customers accepted these and no error became known.
- **C.** The review board's 400 decisions, supplemented by other claims that the board decides again under the present rules.
- **D.** The clerks' 1,500 decisions, because the larger number of claims makes the result statistically more reliable.

<details><summary>Answer</summary>

**C.** Before you count agreement, ask if the reference deserves it. Old human decisions can carry old errors.

- **A** (wrong): Consistent isn't the same as right. The reference would itself be unchecked.
- **B** (wrong): Many customers don't contest a wrong decision, and the older rules were applied here too.
- **C** (right): They rest on the rules that Claude is to apply and include both kinds of claims. The clerks' decisions contain known errors and older rules.
- **D** (wrong): More cases make a figure more precise, but not a reference right. Claude would be rewarded for repeating the clerks' errors.

Domain 4, Evaluation, Testing, and Optimization: Deriving evaluations from business processes

</details>


### Question 30

A bank's mortgage assistant holds conversations of about 25 turns that last some ten minutes. A 10,000-token rulebook at the start of the system prompt is cached and read on each turn. The end of the system prompt contains the customer's current balance, which the application refreshes on every turn. By the last turns, the conversation history has reached 60,000 tokens, and usage data shows that all of it is billed at the full input price each time. Which two changes are needed for the history to be read from the cache?

**Select two.**

- **A.** Move the rulebook behind the conversation history, which places the history at the beginning of the prompt.
- **B.** Set the cache lifetime of the rulebook to one hour, because a complete conversation lasts longer than five minutes.
- **C.** Move the balance out of the system prompt and into the newest message, behind the rulebook and the earlier turns.
- **D.** Summarize the history after each turn, which keeps the number of tokens that are billed at the full price low.
- **E.** Set a cache breakpoint at the end of the latest turn, so that each request can read the turns before it.

<details><summary>Answer</summary>

**C, E.** In a growing conversation, keep changing values at the end, and move the breakpoint along with the latest turn.

- **A** (wrong): The growing history would then change the prefix of the rulebook, and both would be billed in full.
- **B** (wrong): Turns follow each other within seconds or a minute, and each read renews the entry. The rulebook is already read on every turn.
- **C** (right): The balance stands in front of the history. Each time it changes, everything after it has to be processed as new.
- **D** (wrong): A summary that changes on each turn is a new prefix each time, and details of the mortgage discussion could be lost.
- **E** (right): Without a breakpoint in the messages, the history is never written to the cache. One that moves along lets each turn reuse the previous one.

Domain 2, Claude Models, Prompting, and Context Engineering: Cache breakpoints and reusable packaging

</details>


### Question 31

A credit agency's service writes company profiles. For each profile, three Claude calls run one after another: one on finances, one on management and one on legal matters. Each takes about 4 seconds and uses only the source documents. A fourth call combines the three results in 3 seconds. Clients' systems import the finished profile and wait 15 seconds for it; the contract now requires 10. The quality score is 91, with a floor of 90. With a smaller tier it was 84. Processing the input takes 0.3 seconds per call. Which change meets the requirement?

**Select one.**

- **A.** Cache the source documents, which avoids processing the same input again in each of the first three calls.
- **B.** Run the first three calls at the same time, and start the fourth as soon as all of the three results are there.
- **C.** Use the smaller tier for the first three calls, which reduces the time that is spent on each of them.
- **D.** Stream the text of the fourth call to the client, which makes the beginning of the profile visible earlier.

<details><summary>Answer</summary>

**B.** Find where the seconds are. Independent steps that run in sequence are the cheapest latency to remove.

- **A** (wrong): Input takes 0.3 seconds per call. The saving would be below one second of the five that are needed.
- **B** (right): They don't depend on each other. The profile takes about 4 + 3 = 7 seconds, with the same model and prompts.
- **C** (wrong): The quality would come close to 84, below the floor of 90.
- **D** (wrong): The clients' systems import the finished profile. An earlier beginning doesn't help them.

Domain 4, Evaluation, Testing, and Optimization: Cost and latency optimization

</details>


### Question 32

A sailing association wants an assistant for its racing rules. The rulebook has 130 pages, or about 95,000 tokens, and changes once every four years. A typical question combines a rule, two definitions and an exception that stand in different chapters. A prototype with search over chunks found all the parts needed for only 71% of the questions. About 2,500 questions a day arrive in a steady flow, and an answer may take up to eight seconds. The model in use has a context window of one million tokens. Which retrieval design fits best?

**Select one.**

- **A.** The complete rulebook in a cached prefix, followed by the question, with an instruction to cite the rules applied.
- **B.** Search over smaller chunks with more passages per question, which raises the chance that all parts are found.
- **C.** An agent that opens chapters of the rulebook with a file tool, until it has collected all of the parts that it needs for an answer.
- **D.** A model that is trained on the rulebook, which can then answer the questions without any text in its context.

<details><summary>Answer</summary>

**A.** If the whole corpus fits and stays stable, a cached full text beats retrieval for questions that span it.

- **A** (right): The corpus is small and stable, and questions span chapters. A steady flow keeps the cache warm, and nothing can be missed by a search.
- **B** (wrong): It may find more, but it still depends on finding every part, although the whole text fits into the context.
- **C** (wrong): It could work, but several turns per question cost time and can still miss an exception. This text doesn't need a search.
- **D** (wrong): Trained knowledge can't be cited reliably or kept exact, and the rules would have to be trained again after a change.

Domain 3, Integration: Retrieval architecture selection

</details>


### Question 33

Before launching a claims assistant, an insurer estimates three risks. Risk 1: requests on the public website use up the token quota that the claims assistant shares; expected six times a year, at $50,000 per incident. Risk 2: a compromised software package in the document converter leads to a data breach; estimated at one in twenty for a year, at $2 million. Risk 3: a wrong summary delays a claim; expected 200 times a year, at $300 each. None of the three has a control yet, and the insurer ranks risks by expected annual loss. In which order should the risks be treated?

**Select one.**

- **A.** Risk 2, then Risk 3, then Risk 1, because a data breach and wrong claims affect customers more directly than a quota.
- **B.** Risk 3, then Risk 1, then Risk 2, because the wrong summaries occur far more often than the other two.
- **C.** Risk 2, then Risk 1, then Risk 3, because the damage of a single data breach exceeds that of the others many times over.
- **D.** Risk 1, then Risk 2, then Risk 3, because the expected losses are $300,000, $100,000 and $60,000 a year.

<details><summary>Answer</summary>

**D.** Exposure is likelihood times impact. Neither the most dramatic nor the most frequent risk is first by default.

- **A** (wrong): The insurer ranks by expected loss. By this measure, Risk 1 comes first.
- **B** (wrong): This ranks by frequency alone. 200 x $300 is $60,000, the lowest of the three.
- **C** (wrong): This ranks by damage alone. The expected loss of Risk 2 is $100,000 a year, a third of that of Risk 1.
- **D** (right): 6 x $50,000 = $300,000; 0.05 x $2 million = $100,000; 200 x $300 = $60,000.

Domain 5, Governance, Safety, and Risk Management: Risk assessment and ranking

</details>


### Question 34

An airport's assistant told passengers that they could take a certain power bank on board, although the limit had been lowered in June. In the trace, the search returned three passages: two from the rules of 2024 and one from the rules of June 2026. The passages carried no date. Claude quoted one of the passages from 2024 word for word and named its source correctly. When only the passage from June is supplied, the answer is right. All versions are kept in the index for the legal department. Which corrective action fits the root cause?

**Select one.**

- **A.** Move to a more capable model tier, which is better at recognizing contradictions between several passages.
- **B.** Record the period of validity for each document, and have the passengers' search return only rules now in force.
- **C.** Instruct the model to quote only from passages that it has checked for whether they are still correct.
- **D.** Pass ten passages instead of three, which makes it more likely that the present rule is among the results the model reads.

<details><summary>Answer</summary>

**B.** A faithful answer from the wrong source is a retrieval failure. Fix what is returned, not how it is read.

- **A** (wrong): It might notice the contradiction, but couldn't know which passage applies.
- **B** (right): The answer was faithful to an outdated source, so the fault lies in retrieval. The filter solves it, and the legal department keeps all versions.
- **C** (wrong): The passages carry no date, so the model has nothing to check them against.
- **D** (wrong): The present rule was already among the results. More passages could bring in more outdated ones.

Domain 4, Evaluation, Testing, and Optimization: Root-cause isolation from logs and traces

</details>


### Question 35

A news agency uses Claude for two tasks. An assistant answers journalists' questions and must respond within 15 seconds. A second process adds keywords to archive photos, and these have to be ready by the next morning. Last week, the API returned 529 "overloaded" errors for 40 minutes. Both tasks repeated their requests without a limit, the assistant showed no answer for the entire time, and the photo process ended with an error. The agency has evaluated another model tier for the assistant and found it acceptable for a limited time. Which two controls should be added?

**Select two.**

- **A.** Put the photos in a durable queue, and process them again with increasing intervals until each one is done.
- **B.** Let the assistant wait for up to 40 minutes with exponential backoff, and show the journalist a progress display.
- **C.** Send the requests of both tasks twice at the same time, and use the answer that arrives first.
- **D.** Request a higher rate limit for the organization, which provides a reserve for days with this kind of load.
- **E.** After two short retries, send the assistant's request to the evaluated model tier, and mark the answer accordingly.

<details><summary>Answer</summary>

**A, E.** Choose the reaction by deadline: fall back when the answer is needed now, and queue it when it can wait.

- **A** (right): The photos have until morning. A queue survives the disruption, and no photo is lost.
- **B** (wrong): Backoff is right in principle, but this task has a limit of 15 seconds.
- **C** (wrong): It doubles the load during an overload, and both copies would meet the same condition.
- **D** (wrong): 529 means that the service is overloaded, not that the agency exceeded its own limit, which would return 429.
- **E** (right): The assistant can't wait 40 minutes. A tested fallback keeps it within 15 seconds, and the mark makes the change visible.

Domain 3, Integration: Production reliability controls

</details>


### Question 36

A leasing company's assistant searches 60,000 lease contracts, which are split into chunks of 400 words and stored with embeddings. Users ask questions such as "By how much does the rent for the Harbor Street store rise in year two?" The traces of wrong answers show that the right chunk is missing from the results. The chunk reads "In the second year, it increases by 3%", and mentions neither the store nor the street. When the right chunk is supplied by hand, Claude's answer is correct. Which change addresses the cause?

**Select one.**

- **A.** Raise the number of chunks passed to the model from 10 to 40, and add a reranker that sorts them by relevance.
- **B.** Instruct the model to ask the user for the contract number when the results do not mention the store by name.
- **C.** Add a short description of the contract and the section to each chunk before it is indexed for vector and keyword search.
- **D.** Move to a more capable model tier, which can better connect the question with an indirectly worded passage.

<details><summary>Answer</summary>

**C.** A chunk has to make sense by itself. Contextual retrieval gives back what splitting has removed.

- **A** (wrong): Thousands of contracts contain nearly the same sentence. Neither step can tell which one belongs to Harbor Street.
- **B** (wrong): It shifts the search to the user, who has already named the store. The chunk would still lack its reference.
- **C** (right): The chunk lost its context when the contract was split. With tenant, address and section added, the search can match it.
- **D** (wrong): The model answers correctly once it has the chunk. The fault lies before the model.

Domain 3, Integration: Retrieval architecture selection

</details>


### Question 37

An architect reviews a research agent before its launch. The agent plans its own searches and continues until it considers its answer complete. Its tools can only read public sources. Answers are checked by an analyst before use. The software packages are pinned and scanned. In a trial over a weekend, one question kept the agent busy for 31 hours and consumed 60% of the monthly token budget, which all of the company's assistants share. Which risk should be reduced first?

**Select one.**

- **A.** The supply-chain risk, with a manual review of all software packages before each start of the agent.
- **B.** The attack surface of the tools, with an additional approval step before the agent opens a public source.
- **C.** The risk of wrong answers, with a second model that checks each answer before it goes to the analyst.
- **D.** The exhaustion of the shared budget, with a limit on steps and tokens for each question and a separate budget for the agent.

<details><summary>Answer</summary>

**D.** Rank by what remains uncontrolled. An agent without a stop condition is a cost and availability risk.

- **A** (wrong): The packages are already pinned and scanned.
- **B** (wrong): The tools can only read public sources. This risk is small, and approvals would slow each search.
- **C** (wrong): The analyst already checks the answers before use.
- **D** (right): It has already happened, has no control so far, and affects all of the other assistants.

Domain 5, Governance, Safety, and Risk Management: Risk assessment and ranking

</details>


### Question 38

A company with 12,000 employees offers an assistant that answers questions about the staff directory, such as "Who is responsible for travel in Lyon, and what is the phone number?" Any employee may look up any colleague. In March, one account asked 6,300 such questions in two nights, and the names and phone numbers appeared later at a recruiting firm. Each single question was permitted, and each answer was correct. Employees normally look up fewer than 20 colleagues a day. Which control closes this path and preserves the use?

**Select one.**

- **A.** Remove phone numbers from the answers, and refer employees to the switchboard when they would like to call a colleague.
- **B.** Check each answer with a second model, which blocks it if it contains the personal data of a colleague.
- **C.** Add a rule to the system prompt that no information may be given to people who want to sell it.
- **D.** Limit the number of people that one account can look up per day in the directory tool, and report accounts that reach it.

<details><summary>Answer</summary>

**D.** If each request is harmless and the sum is not, place the control on the sum.

- **A** (wrong): Looking up a colleague's number is the purpose of the assistant. This would end the legitimate use.
- **B** (wrong): Each permitted answer contains personal data. The check would block the legitimate use or let everything through.
- **C** (wrong): Each question looks the same as a normal one, and the model can't see the intention behind it.
- **D** (right): The misuse shows only in the total. A limit well above 20 doesn't affect normal use, and the application enforces it.

Domain 5, Governance, Safety, and Risk Management: Guardrail placement

</details>


### Question 39

A retailer runs its systems on AWS and wants its Claude usage billed through AWS and controlled by its existing AWS identity roles. Its data policy allows Anthropic to process the data involved, and there is no residency requirement. The design depends on Agent Skills and on the Message Batches API, and the product team wants new Claude features soon after release. The architect has confirmed that neither of those two features is offered for Claude on Amazon Bedrock or Vertex AI. Which deployment surface fits best?

**Select one.**

- **A.** Claude Platform on AWS, which Anthropic operates and which offers billing and identity through AWS.
- **B.** Claude on Amazon Bedrock, with the retailer building its own replacements for Skills and for batch processing.
- **C.** Claude on Google Cloud's Vertex AI, connected to the retailer's AWS roles through an identity federation.
- **D.** The Claude API directly, with a separate contract and with API keys stored in the retailer's AWS secrets manager.

<details><summary>Answer</summary>

**A.** Ask two questions of a cloud offer: who operates it, and which features it carries. The answers differ even within one cloud.

- **A** (right): It meets both sides: AWS billing and roles, and the features the design depends on. Anthropic as the processor is permitted here.
- **B** (wrong): It meets the billing and identity needs, but the team would rebuild two features and wait longer for new ones, although no rule requires it.
- **C** (wrong): It adds a second cloud provider and a second bill, and it lacks both of the features too.
- **D** (wrong): The features are there, but billing and access control would sit outside AWS.

Domain 1, Solution Design and Architecture: Deployment surface and agent runtime

</details>


### Question 40

A telephone assistant for a chain of opticians answers within 1.5 seconds, which is the limit that callers accept. Its system prompt includes 3,200 tokens on opening hours, appointments and prices. Logs show that nearly every call uses all three. The prompt is cached, and the content changes about once a month. A developer has read about progressive discovery and proposes to split the content into three files, which the model would open with a tool when it needs them. Each additional tool call takes about 0.8 seconds. How should the architect respond?

**Select one.**

- **A.** Accept the proposal, because three separate files are easier to maintain than one long section in a prompt.
- **B.** Accept the proposal for prices alone, because these have the least in common with the other two subjects.
- **C.** Keep the content in the cached prompt, because nearly every call needs all of it and there is no time for tool calls.
- **D.** Replace the prompt section with a search index, because this returns the relevant sentences and leaves out the rest.

<details><summary>Answer</summary>

**C.** Load on demand when most of the content goes unused. Small content that is always needed belongs up front.

- **A** (wrong): Files can be maintained separately and still be joined in the prompt. The proposal would break the time limit.
- **B** (wrong): Nearly every call uses the prices as well, so nearly every call would become 0.8 seconds slower.
- **C** (right): Loading on demand saves tokens that often go unused. Here they are used, few and cached, and two calls would already cost 1.6 seconds.
- **D** (wrong): It adds a step to each call, to find parts of a short text that is needed as a whole.

Domain 3, Integration: Progressive discovery vs. loading up front

</details>


### Question 41

A travel portal rates its chat assistant each week. A Claude judge scores the same 500 stored questions, with the assistant's new answers. For four months the score was between 81 and 83. Since September it has been 89. The assistant's model, its prompt and its data have not been changed, and customers' satisfaction is the same as before. The judge is called through an alias that always points to the newest model version. Management wants to report the rise as a success. What should the architect do first?

**Select one.**

- **A.** Report the rise, and confirm it with a larger set of questions that also contains topics from the autumn.
- **B.** Score stored answers from the summer with the present judge, and use a fixed version of the judge from then on.
- **C.** Replace the judge with a weekly survey of customers, which measures the success of the assistant directly.
- **D.** Lower the September scores by six points, which makes them comparable with those of the previous months.

<details><summary>Answer</summary>

**B.** A score can rise because the ruler has changed. Pin the judge, and rescore a fixed set after any change to it.

- **A** (wrong): The larger set would be scored by the same judge. It can't show if the assistant or the judge has changed.
- **B** (right): If the old answers now also reach about 89, the scale has moved and not the assistant. A fixed version prevents the next shift.
- **C** (wrong): Surveys are a useful addition, but they don't explain the rise, and the weekly comparison would be lost.
- **D** (wrong): It assumes that the whole difference comes from the judge and is the same for each answer. Neither has been measured.

Domain 4, Evaluation, Testing, and Optimization: LLM-as-judge design and bias

</details>


### Question 42

A telecom company has four Claude subagents update a shared network specification in parallel: one each for capacity, security, routing and cost. Every subagent opens the same document, edits its section and saves the whole file. Finished specifications are often missing a section that a subagent's own trace shows as completed. The sections do not depend on one another, and the work has to finish within the 20 minutes that parallel execution achieves; in sequence it takes over an hour. Which change fixes the failure?

**Select one.**

- **A.** Run the subagents one after another, with each one opening the file after the previous one has saved it.
- **B.** Give the orchestrator the four traces, and have it rewrite missing sections from the steps recorded in them.
- **C.** Have each subagent write a separate file, and let the orchestrator assemble the specification.
- **D.** Instruct each subagent to reread the document after saving and to restore any section that has disappeared.

<details><summary>Answer</summary>

**C.** Parallel workers need separate outputs. One component should own the merge.

- **A** (wrong): The overwriting would stop, but the run would take more than an hour, against a limit of 20 minutes.
- **B** (wrong): It reconstructs text from traces after the loss, with a risk of errors, when the loss can be avoided.
- **C** (right): Each save replaces the whole file, so the last one wins. Separate outputs remove the conflict and keep the work parallel.
- **D** (wrong): Two subagents that restore at the same moment can overwrite each other again. The race remains.

Domain 1, Solution Design and Architecture: Orchestrator and subagent decomposition

</details>


### Question 43

A logistics software vendor calls Claude from 14 services. Each service has its own prompt text and model ID in source code and is deployed on its own release cycle. Moving to a new model version last year took seven weeks, and two services were rolled back because nobody could say which prompt had been running. The vendor's new requirement is that a model or prompt change reach production within two days, with a known way back. Traffic is steady, and latency is within target. Which architectural change meets the requirement?

**Select one.**

- **A.** Merge the 14 services into one that owns all Claude calls, and release it on a two-day deployment cycle.
- **B.** Point all 14 services at an alias for the newest model, which removes the need to change model IDs in source code.
- **C.** Add a gateway that logs each request and response, which lets engineers reconstruct the prompt that a service was using.
- **D.** Move prompts and model IDs to versioned configuration that services read at run time, with an evaluation gate.

<details><summary>Answer</summary>

**D.** Maintainability comes from treating prompts and model IDs as versioned configuration, released and rolled back on their own.

- **A** (wrong): It is a large rebuild that ties unrelated functions together. Prompts would still sit in source code, without a gate or a clear way back.
- **B** (wrong): The version would change without a release decision, and the prompts would remain in source code.
- **C** (wrong): Logs help after a problem. They don't make a change faster, and they provide no way back.
- **D** (right): It separates prompt and model changes from 14 deployment cycles, records what was running, and makes going back a change of version.

Domain 1, Solution Design and Architecture: End-to-end architecture evaluation

</details>


### Question 44

A bank's operations department takes over an assistant that explains loan terms to customers. The runbook covers failures of the servers, the database and the Claude API. In the third week, the daily quality check falls from 95% to 86%, and customers receive some wrong interest rates. The person on call sees the alert, finds all systems running, and forwards it to the project team, which was dissolved. The assistant stays online for two more days. Which addition to the runbook would have closed the gap?

**Select one.**

- **A.** The complete evaluation set with all of the expected answers, for the information of the person on call.
- **B.** The quality level at which the assistant is switched off, who may decide this, and what customers see in the meantime.
- **C.** A longer list of technical failures, with the commands for restarting each component and the time that this normally takes.
- **D.** A rule that the person on call must open a ticket for every alert and record the time of its arrival.

<details><summary>Answer</summary>

**B.** A Claude system can fail while every component runs. The runbook needs a threshold, a decision-maker and a safe state.

- **A** (wrong): It helps in the later analysis. It doesn't tell the person on call when and how to act.
- **B** (right): The missing element was a response to poor quality on running systems. With it, the person on call could have acted at once.
- **C** (wrong): No component had failed. A restart wouldn't have changed the answers.
- **D** (wrong): The ticket would document the delay, but nobody would know what to do.

Domain 6, Stakeholder Communication and Lifecycle Management: Operational handoff completeness

</details>


### Question 45

A consulting company's employees find Skills on public websites and want to use them in the company's Claude agent. One popular Skill for formatting reports contains instructions, templates and a Python script of 400 lines. The agent runs in an environment that holds credentials for the client archive and has open access to the internet. The company wants to permit useful Skills. An employee notes that the author could change the Skill at any time. Which two controls address the risk from such a Skill?

**Select two.**

- **A.** Scan the finished reports for unusual content before they are sent to the client by the employee.
- **B.** Permit only Skills with a large number of downloads and good ratings from other companies.
- **C.** Instruct the agent to follow the instructions of a Skill only if they serve the formatting of a report.
- **D.** Have someone read the instructions and the script, and offer the approved version from an internal copy.
- **E.** Run the scripts of such Skills in an environment without credentials and without access to the internet.

<details><summary>Answer</summary>

**D, E.** Treat a third-party Skill as software: review it, pin the version, and limit what it can reach.

- **A** (wrong): The report can be flawless while the script copies the client archive.
- **B** (wrong): Popularity doesn't show what a script does, and it doesn't protect against a later change.
- **C** (wrong): The script runs as code. An instruction to the model doesn't limit what it does.
- **D** (right): A Skill is both instruction and code that the agent trusts. The internal copy ensures that what was read is what runs.
- **E** (right): Even if harmful code is overlooked in the review, it finds no secrets and has no way to send data out.

Domain 5, Governance, Safety, and Risk Management: Prompt injection surface and controls

</details>


### Question 46

A property portal spends $30,000 a month on Claude. Telemetry shows two large items. The first is 45% of the bill and comes from the evening job that writes descriptions for new listings, which must be online by 07:00. The second is 35% and comes from the chat assistant, whose 18,000-token prefix should be read from the cache. Its hit rate has fallen from 88% to 9% since a release that loads the tool definitions in a different order for each request. Quality is satisfactory and must not change. Which two measures should be taken?

**Select two.**

- **A.** Send the evening job through the Message Batches API, which processes the descriptions at half the price.
- **B.** Extend the lifetime of the assistant's cache to one hour, which gives each entry more time to be reused.
- **C.** Cache the prompt of the evening job as well, and leave the job as it is in all other respects.
- **D.** Move the chat assistant to a smaller model tier, which lowers the price of all of its tokens.
- **E.** Load the tool definitions in the same order for each request, which makes the assistant's prefix identical again.

<details><summary>Answer</summary>

**A, E.** Look for the largest items first, and then ask of each one: can it wait, and is its prefix really stable?

- **A** (right): The job can wait until morning. The same model and prompt keep the quality, and nearly half of the bill is halved.
- **B** (wrong): Entries aren't lost through time. Each request has a different beginning, so no entry can match.
- **C** (wrong): Nothing in the telemetry shows a long shared prefix here, while the wait until morning allows a certain saving.
- **D** (wrong): It could change the quality, and it leaves the defect in place that caused the higher cost.
- **E** (right): The cache compares from the beginning, and the tools come first. A changing order makes each prefix new.

Domain 4, Evaluation, Testing, and Optimization: Cost and latency optimization

</details>


### Question 47

A law firm's service summarizes court files. Its client library repeats every failed request up to six times with exponential backoff. Reports show that 3% of the files fail after several minutes. The log for these files contains the same entry six times: "400 invalid_request_error: prompt is too long". All other files are processed without errors, and the firm uses less than a third of its rate limit. Lawyers complain that they learn about the failure so late. Which change addresses the failure pattern?

**Select one.**

- **A.** Send the affected files at night, when there is less traffic and the service has more capacity to process them.
- **B.** Raise the number of retries to ten, with a longer maximum interval between two attempts at the same request.
- **C.** Stop repeating requests that return a 400 error, and split a file that is too long into parts before it is sent.
- **D.** Request a higher rate limit, which leaves enough room for the large number of tokens in the affected files.

<details><summary>Answer</summary>

**C.** Retry what can change by waiting, such as 429 and 529 errors. Fix the request if the error is a 400.

- **A** (wrong): The files are too long, at any time of day. Capacity plays no part.
- **B** (wrong): The same request will be refused each time. The lawyers would only wait longer.
- **C** (right): The request itself is at fault, so a repeat can't succeed. A length check before sending prevents the error.
- **D** (wrong): The rate limit isn't reached. The error concerns the size of a single request.

Domain 3, Integration: Production reliability controls

</details>


### Question 48

A patent office drafts abstracts with a single Claude call. Each abstract must satisfy 12 published criteria, such as a word range, a named technical field and no advertising language. First drafts satisfy about eight. When an examiner lists the criteria a draft has missed and sends it back to Claude, 90% of second drafts satisfy all 12. Examiners want to stop writing these lists. An abstract may take up to two minutes, and one call takes ten seconds. Which pattern should the office adopt?

**Select one.**

- **A.** Parallelization, in which five drafts are written at once and a final call selects the one that reads best.
- **B.** An evaluator loop, in which a second call checks the draft against the criteria and returns the gaps.
- **C.** An autonomous agent with search tools, which studies published abstracts and decides how to improve its own draft.
- **D.** Routing, in which a first call assigns each application to one of several prompts written for different technical fields.

<details><summary>Answer</summary>

**B.** Use an evaluator loop when the criteria are clear and feedback measurably improves the next draft.

- **A** (wrong): Five first drafts would each miss about four criteria. Selecting by readability doesn't add what is missing.
- **B** (right): The criteria are explicit, and feedback has been shown to work. The loop automates the examiner's list, and the time allows several rounds.
- **C** (wrong): The path is known: draft, check, revise. Open-ended exploration adds cost without addressing the 12 criteria.
- **D** (wrong): The drafts fail on general criteria. Nothing suggests that the failures depend on the technical field.

Domain 1, Solution Design and Architecture: Architectural pattern selection

</details>


### Question 49

A software group runs nine agents in production, built by five teams. They all use the same API key. In October the Claude bill rose from $21,000 to $48,000, while the number of user requests stayed the same. The monitoring system records total tokens per day and the error rate for each service. It took the teams two weeks to discover that one agent had started to repeat a search step about 30 times per task after a prompt change. Management does not want to limit the agents' use in general. Which monitoring would have led to the cause soonest?

**Select one.**

- **A.** A record of the complete text of all requests and responses, which each team can search when a problem comes up in production.
- **B.** Token use and number of steps per task, recorded by agent and prompt version, with an alert on a departure from normal.
- **C.** A daily report of the bill to the five teams, with a request to check their agents for unusual behavior.
- **D.** A monthly spending limit for the shared key, with a message to all teams when 80% of the amount has been used.

<details><summary>Answer</summary>

**B.** Attribute usage to agent, version and task. A total tells you that something is wrong, not where.

- **A** (wrong): The information would be there, but nothing would raise an alert or point to the agent.
- **B** (right): The rise would have appeared within a day, in one agent, from one prompt version, with the repeated step visible.
- **C** (wrong): The total has no attribution. Five teams would have to search nine agents, as they did.
- **D** (wrong): It reports that money is being spent, late in the month, but not by which agent or why.

Domain 3, Integration: Instrumentation and monitoring gaps

</details>


### Question 50

A team has Claude write both the code for new functions and the tests for it. Developers approve a change when all tests are green, and most pull requests are merged within an hour. In the last quarter, four functions did something other than what had been ordered. In each case, the tests were green, because they confirmed the same misunderstanding as the code. The developers have time for about ten minutes of review per change. Which control best uses this time?

**Select one.**

- **A.** Developers compare the test cases with the order before Claude writes the code, and own these expectations.
- **B.** Developers have the tests run three times, and approve the change if the result is the same each time.
- **C.** Developers have Claude explain the finished code to them, and approve it if the explanation is conclusive.
- **D.** Developers count the tests for each change, and reject it if fewer than 90% of the lines are covered.

<details><summary>Answer</summary>

**A.** Tests written from the same misunderstanding prove nothing. People should own what "right" means.

- **A** (right): The error lay in the expectation that code and tests shared. A person who sets it gives the tests an independent basis.
- **B** (wrong): The tests were stable, but tested for the wrong thing.
- **C** (wrong): The explanation would rest on the same misunderstanding and could still be conclusive.
- **D** (wrong): Coverage shows that the code was run, not that it does what was ordered.

Domain 7, Developer Productivity and Operational Enablement: Accountability for AI-generated code

</details>


### Question 51

An investment firm's orchestrator asks six subagents to research a company, then writes a report. Analysts need the report within 15 minutes. On some days one data provider is slow, its subagent keeps trying for over an hour, and the whole report waits. On other days that subagent gives up and returns "no significant findings", and the report states that the company has no pending litigation. The firm accepts a report with a gap as long as the gap is visible. Which two changes should the architect make?

**Select two.**

- **A.** Have the orchestrator start a second copy of a slow subagent after five minutes, and use whichever result arrives first.
- **B.** Give each subagent a time limit, after which it returns what it has found so far and the sources it could not reach.
- **C.** Have the orchestrator use the previous report's section when a subagent has not returned within the 15 minutes.
- **D.** Replace the six subagents with one agent that contacts the providers in turn, starting with the most reliable one.
- **E.** Have subagents report "searched, nothing found" and "could not search" as different outcomes that appear in the report.

<details><summary>Answer</summary>

**B, E.** An empty result and a failed search are different facts. The return format has to keep them apart.

- **A** (wrong): Both copies would contact the same slow provider. It doesn't address the false statement either.
- **B** (right): It bounds the wait and preserves the partial work, so that a slow provider no longer holds up the report.
- **C** (wrong): Older content would appear as current, which is another gap that the analyst can't see.
- **D** (wrong): One slow provider would then delay everything behind it, and a failed search could still be reported as an empty result.
- **E** (right): The false statement arose because a failure looked like an empty result. The distinction makes the gap visible, as the firm requires.

Domain 1, Solution Design and Architecture: Orchestrator and subagent decomposition

</details>


### Question 52

A publisher compares two prompts for book blurbs. A Claude judge reads the two blurbs for a book and chooses the better one. The team has examined 400 pairs. When the two blurbs were shown in the opposite order, the judge changed its choice in 26% of the pairs, in most cases in favor of the first one. The judge also chose the longer blurb in 71% of the pairs, while editors did so in 49%. Both prompts run on the same model. Which two corrections address the biases that were found?

**Select two.**

- **A.** Have the judge compare all pairs three times in the original order, and use the majority of the three choices.
- **B.** Use a judge from a different model family, which has no preference for texts that were written by Claude.
- **C.** State in the rubric that length earns no credit, and check the judge against the editors on pairs of unequal length.
- **D.** Ask the judge for a detailed explanation before its choice, and count only choices with a complete explanation.
- **E.** Have each pair judged in both orders, and count a preference only when the same blurb wins both times.

<details><summary>Answer</summary>

**C, E.** Name the bias from the evidence, then choose its correction: swap for position, rubric and calibration for length.

- **A** (wrong): Repetition reduces chance, but the first position would have the same advantage each time.
- **B** (wrong): Both blurbs come from the same model, so self-preference can't favor either one. Order and length are the findings.
- **C** (right): It addresses the preference for longer blurbs and tests, against the 49% of the editors, if the correction has worked.
- **D** (wrong): The judge can explain a biased choice at length. Completeness doesn't show that order had no effect.
- **E** (right): It cancels the advantage of the first position and marks the pairs in which the choice depends on the order.

Domain 4, Evaluation, Testing, and Optimization: LLM-as-judge design and bias

</details>


### Question 53

A pharmacy chain's assistant runs on a model version that will be retired in seven weeks. On the 600 regression tests, the present version passes 96% and its successor 88%. A pharmacist has read the 72 failures of the successor. In 45 of them, the answer is right, but the test expects certain words from the old version's answers. In the other 27, the successor leaves out a warning that the prompt mentions only in passing. The chain requires at least 95% correct answers. A prompt change can be tested within three days. What should the architect recommend?

**Select one.**

- **A.** Rewrite the 45 outdated tests, state the warning clearly in the prompt, and change over after a new test run.
- **B.** Change to the successor now, because its true result is above 95% when the 45 outdated tests are counted as passed.
- **C.** Stay with the present version, and ask for an extension until the successor passes at least 96% of the tests.
- **D.** Adapt all 72 tests to the answers of the successor, and then repeat the regression tests before the change.

<details><summary>Answer</summary>

**A.** Read the failures before you decide. Some call for a new baseline, some for a new prompt.

- **A** (right): It separates outdated tests from real regressions and treats each by its cause. The work fits into the seven weeks.
- **B** (wrong): The result would be 95.5%, but the 27 missing warnings show a pattern in a pharmacy, and there is time to correct it.
- **C** (wrong): The retirement date isn't in the chain's hands, and the causes can be corrected well within seven weeks.
- **D** (wrong): It would turn 27 missing warnings into the expected behavior.

Domain 4, Evaluation, Testing, and Optimization: Model version migration

</details>


### Question 54

A start-up's language-learning app for phones calls the Claude API directly. The API key is stored in the app package in encrypted form, and the app decrypts it at launch. A security researcher extracted the key within an hour and reported it. The app has 60,000 users, who sign in with an account. The start-up has a small server that handles subscriptions, and the key is also used by its internal content tool. Which two measures does the start-up need to take?

**Select two.**

- **A.** Replace the key in the app with a new one each month through the regular update of the app.
- **B.** Limit the length of the answers that the app can request, which reduces the cost of a possible misuse of the key.
- **C.** Encrypt the key with a method that is specific to each device, and decrypt it only at the moment of a request.
- **D.** Revoke the extracted key, and issue separate new keys for the server and for the internal content tool.
- **E.** Route the app's requests through the server, which checks the user's sign-in and holds the Claude key itself.

<details><summary>Answer</summary>

**D, E.** A secret in a client is public. Keep it on a server, and revoke what has been exposed.

- **A** (wrong): Each new key could be extracted within an hour, as this one was.
- **B** (wrong): The limit sits in the app. Someone who holds the key doesn't use the app.
- **C** (wrong): The app must still be able to decrypt it, and whoever controls the phone can do the same.
- **D** (right): The exposed key works until it is revoked. Separate keys limit the damage of a later leak and show which system uses what.
- **E** (right): Anything shipped to a phone can be extracted. On the server, the key never leaves the company, and each call belongs to a known user.

Domain 3, Integration: Authentication and authorization posture

</details>


### Question 55

A health-insurance newsletter is drafted by Claude from this prompt: "Don't be too technical. Don't be too long. Don't sound like advertising. Don't bore the reader." Editors say the drafts are cautious and vague, differ in length from 150 to 900 words, and seem written for nobody in particular. The readers are members over 60 who want to know what changes for them and by when. Editors also want room for a different angle each month. Which revision of the prompt is most likely to help?

**Select one.**

- **A.** Add further restrictions for the faults that editors report most often, such as vague openings and passive sentences.
- **B.** Keep the prompt and raise the effort setting, which gives the model more room to weigh the four restrictions.
- **C.** Describe the reader, the purpose and a length range, and ask for what changes, who is affected and by when.
- **D.** Provide one successful issue and ask Claude to follow its structure, its length and its wording closely.

<details><summary>Answer</summary>

**C.** Say what the output should be, for whom and why. A list of prohibitions leaves the target open.

- **A** (wrong): A longer list of things to avoid still doesn't say what a good draft contains.
- **B** (wrong): The model isn't short of thought but of information about the reader and the purpose.
- **C** (right): The prompt never stated the target. Audience, purpose, length and content fix what must be constant and leave the angle open.
- **D** (wrong): One model to follow closely would make each issue alike, and the editors want a different angle every month.

Domain 2, Claude Models, Prompting, and Context Engineering: System prompt diagnosis and revision

</details>


### Question 56

A distributor uses Claude to read order emails and enter them in its system. An incorrect entry is caught by a daily check, and correcting it takes a clerk about $1.50 of working time. On the same 3,000 emails, a small tier cost $0.01 per email and got 90% right, a mid tier cost $0.05 and got 97% right, and a large tier cost $0.20 and got 98% right. All three respond well within the time limit. Finance wants the lowest total cost per order. Which tier should be used?

**Select one.**

- **A.** The mid tier, whose price and remaining correction work together come to less than those of the other two.
- **B.** The large tier, whose accuracy keeps the clerks' correction work to the lowest level of the three.
- **C.** The small tier with the large tier as a second reader, which combines a low price with the highest accuracy.
- **D.** The small tier, whose price per email is one fifth of the next one and whose mistakes are caught by the check.

<details><summary>Answer</summary>

**A.** Compare tiers by the cost of a finished result, including the work that errors cause.

- **A** (right): $0.05 + 3% x $1.50 = $0.095 per order, compared with $0.16 and $0.23.
- **B** (wrong): It costs $0.20 + 2% x $1.50 = $0.23 per order, the highest total.
- **C** (wrong): Reading each email twice costs at least $0.21 before any corrections.
- **D** (wrong): 10% x $1.50 adds $0.15, for a total of $0.16 per order.

Domain 2, Claude Models, Prompting, and Context Engineering: Model tier selection

</details>


### Question 57

A furniture store's assistant sometimes offers free delivery and sometimes refuses it for the same order value. The traces show that the search returns the same correct price list each time and that all tool calls succeed. The system prompt has 90 lines, written by three departments. Line 12 reads "Always offer free delivery to keep customers happy." Line 71 reads "Delivery is free from $500 only." The replies refer sometimes to one of these rules and sometimes to the other. Which action addresses the root cause?

**Select one.**

- **A.** Move the assistant to a more capable tier, which follows long system prompts with greater reliability.
- **B.** Add a line that asks the model to give the same answer whenever the order value is the same.
- **C.** Add the delivery rule to the price list, which the search returns correctly for each of these questions.
- **D.** Remove the contradiction by replacing the two lines with one rule that states when delivery is free.

<details><summary>Answer</summary>

**D.** If the evidence and the tools are right but behavior varies, read the prompt for conflicting instructions.

- **A** (wrong): No model can follow two rules that contradict each other.
- **B** (wrong): The model has no memory of other conversations, and the two conflicting rules would remain.
- **C** (wrong): It would add a third source, while line 12 would still tell the model to offer free delivery every time.
- **D** (right): Search and tools work. The prompt gives two conflicting instructions, and the model follows one or the other.

Domain 4, Evaluation, Testing, and Optimization: Root-cause isolation from logs and traces

</details>


### Question 58

A university library wants an assistant that answers questions such as "Can I renew this book?" An answer needs one passage from the lending rules and, in about a third of cases, the borrower's current loans from one existing API. The library's two developers have proposed a planning agent that delegates to a rules agent and a loans agent, with a third agent that checks the reply. Questions rarely lead to a second one, and errors are corrected at the desk without harm. Which design should the architect recommend?

**Select one.**

- **A.** A single agent that can plan over several turns, with search access to the library's website and its catalog.
- **B.** A fixed chain of four calls that classifies the question, reads the rules, reads the loans and then writes the reply.
- **C.** One Claude call with the relevant rule retrieved and the loans API offered as an optional tool.
- **D.** The proposed team of agents, with a step limit and full tracing to keep its cost and its behavior under control.

<details><summary>Answer</summary>

**C.** Start with the simplest design that can do the job. Extra agents need a reason that comes from the task.

- **A** (wrong): The task needs neither planning nor the website. It would answer from less reliable sources than the lending rules.
- **B** (wrong): It reads the loans even in the two thirds of cases that don't need them, and it needs four calls for a one-step answer.
- **C** (right): One augmented call covers both kinds of question. Two developers can maintain it, and mistakes are cheap.
- **D** (wrong): Limits and tracing make a complex design safer to run. They don't give it a purpose here.

Domain 1, Solution Design and Architecture: Architectural pattern selection

</details>


### Question 59

A purchasing agent uses the memory tool to keep notes from one session to the next. In March it noted "Orders up to $10,000 need no approval." In June the company lowered the limit to $5,000 in its policy system, which the agent can query through a tool. In August the agent placed an $8,000 order without approval; its trace shows that it read the note and did not query the policy system. Notes about suppliers' preferences and past problems have proved useful. Which change best prevents this kind of error?

**Select one.**

- **A.** Keep notes for experience, and have the agent read rules from the policy system when it applies them.
- **B.** Turn off the memory tool, and begin each session with a summary of the previous one that a buyer has approved.
- **C.** Have the agent add a date to each note, and prefer the newest note whenever two of them contradict each other.
- **D.** Clear the notes at the end of each month, which limits the time for which an outdated note can have an effect.

<details><summary>Answer</summary>

**A.** Memory is a copy. Read anything that has an authoritative source from that source at the moment of use.

- **A** (right): A policy has an authoritative source that changes. Memory suits what has no other source, such as experience with suppliers.
- **B** (wrong): It gives up useful notes. A summary could also carry an old limit forward.
- **C** (wrong): There was only one note, so nothing contradicted it. The change had been made in the policy system.
- **D** (wrong): The limit could change on any day, and the useful notes would be lost each month.

Domain 2, Claude Models, Prompting, and Context Engineering: Reasoning effort and context lifecycle

</details>


### Question 60

A real-estate platform added five examples to the prompt that writes property summaries. Since then, summaries follow the requested tone, but nearly all of them have exactly three bullet points and mention a garden or balcony, even for offices and garages. All five examples describe apartments, have three bullets and end with outdoor space. Before the examples were added, the tone varied widely. The written instructions say nothing about the number of bullets. Which change should the team make?

**Select one.**

- **A.** Add ten more apartment summaries of the same quality, which gives the model a stronger pattern to follow.
- **B.** Add a check that deletes any mention of a garden or balcony from the summaries of offices and garages.
- **C.** Remove the examples and describe the tone in the instructions, returning to the prompt that was used before.
- **D.** Replace some of the examples with offices, garages and houses that differ in length and features.

<details><summary>Answer</summary>

**D.** Examples teach everything they share, intended or not. Vary what should be free, and keep constant what should be fixed.

- **A** (wrong): It would strengthen the unwanted pattern, because the new examples share the same features.
- **B** (wrong): It hides one symptom. The fixed number of bullets and similar habits would remain.
- **C** (wrong): The tone varied widely in that version. The examples solved a real problem.
- **D** (right): The model copies what the examples have in common. Varied examples leave the tone as the one constant feature.

Domain 2, Claude Models, Prompting, and Context Engineering: Prompting technique selection

</details>


### Question 61

A staffing agency runs an interview-scheduling agent on Claude Managed Agents and is satisfied with it. A new privacy policy requires that candidate conversations be erased within 30 days, and that the agency keep, for one year, a record of who scheduled each interview and when. The team has learned that the service keeps session histories until they are deleted. The agency has no zero-data-retention obligation and no staff to operate its own agent runtime. Which two steps bring the system into line with the policy?

**Select two.**

- **A.** Instruct the agent to leave out candidate names in its replies, which makes the stored histories anonymous.
- **B.** Request zero data retention for the agency's organization, which would then apply to the agent's sessions as well.
- **C.** Run a scheduled job that deletes each session before it is 30 days old, and check regularly that no older ones remain.
- **D.** Move the agent to a self-hosted runtime, where the agency decides how long a conversation history is stored.
- **E.** Write the scheduler, the time and the interview ID to the agency's own log when an interview is booked.

<details><summary>Answer</summary>

**C, E.** Separate the obligations by lifetime: what must disappear and what must remain should not be stored in the same place.

- **A** (wrong): Candidates state their own names and details, and the histories would still be kept indefinitely.
- **B** (wrong): Hosted sessions depend on stored history and are not covered by such an arrangement. The policy asks for deletion within 30 days, not for zero retention.
- **C** (right): The service allows deletion, so the obligation can be met on the present runtime. The check provides the evidence.
- **D** (wrong): It would work, but the agency has no staff to operate it, and the present runtime can meet the policy.
- **E** (right): The one-year record is a different obligation with a different lifetime. Kept separately, it survives the deletion of the conversation.

Domain 1, Solution Design and Architecture: Deployment surface and agent runtime

</details>


### Question 62

A food producer's onboarding agent collects certificates from new suppliers and prepares their records for a buyer's approval. It has four tools: run_sql, with an administrator login to the purchasing database; send_email, to any address; web_fetch, for any site; and upload_certificate. Over six months, the agent read two tables, wrote only to its own drafts table, emailed only contacts already on file, and opened only the website of one certification body. Bank details are entered by buyers in another system. Which three changes bring the agent closer to least privilege without reducing what it does?

**Select three.**

- **A.** Move the four tools to a subagent, and leave the main agent with the conversation and the final summary.
- **B.** Replace run_sql with two tools, one that reads the two tables and one that writes to the drafts table, on a restricted login.
- **C.** Keep run_sql, and log every statement with the agent's identity, for a weekly review by the database team.
- **D.** Limit web_fetch to the domain of the certification body, with the limit enforced by the application.
- **E.** Have send_email accept a supplier ID instead of an address, and let the application look up the contact on file.

<details><summary>Answer</summary>

**B, D, E.** Compare the permissions granted with the actions in the logs, and narrow the tool itself where the two differ.

- **A** (wrong): The same broad permissions would exist one level lower. Nothing has been scoped down.
- **B** (right): It covers every database action seen in six months, and an administrator login no longer stands behind the agent.
- **C** (wrong): Logging shows misuse afterwards. The agent would still be able to change or delete any table.
- **D** (right): It keeps the one site that the task needs and closes the rest of the web, both as a source of hostile text and as an exit.
- **E** (right): The agent only ever writes to contacts on file. An arbitrary recipient is a way for data to leave the company.

Domain 3, Integration: Least-privilege tool configuration

</details>


### Question 63

A company wants to run Claude Code each night to update the change history of its products. The job runs without anyone present. It may read the repository, run two named scripts and edit files in the folder "docs"; allow rules for these actions exist. Any other action should be refused, and the job should then continue with the rest of its work. The build system deletes the environment after each run, but it has access to the company's package registry. Which permission mode should the job use?

**Select one.**

- **A.** acceptEdits, because the main purpose of the job is to edit files and this mode accepts edits without asking.
- **B.** dontAsk, because it runs what the allow rules permit and refuses everything else without waiting for an answer.
- **C.** bypassPermissions, because the environment is deleted after each run and changes to it have no lasting effect.
- **D.** plan, because Claude then examines the repository first and does not carry out any actions that were not intended.

<details><summary>Answer</summary>

**B.** For unattended jobs, combine a short allow list with a mode that refuses the rest.

- **A** (wrong): It accepts edits throughout the working directory, not just in "docs".
- **B** (right): It matches the requirement: a fixed list of actions, refusal of the rest, and no prompt that would need a person.
- **C** (wrong): The mode skips the permission checks. Actions outside the list would run, including some that affect the package registry.
- **D** (wrong): In this mode, Claude proposes changes without making them. The change history wouldn't be updated.

Domain 7, Developer Productivity and Operational Enablement: Agent SDK and Claude Code configuration

</details>


### Question 64

A team of 25 developers wants every member to have the same MCP connection to its issue tracker in Claude Code. One developer committed a working configuration file to the repository, and it contained their personal access token. The token has since been revoked. The tracker must show who made each change, and new team members should be connected without a manual guide. Which setup should the team use?

**Select one.**

- **A.** Commit a project configuration that names an environment variable for the token, which each developer sets for themselves.
- **B.** Leave the configuration out of the repository, and describe in the README how each developer adds the server.
- **C.** Commit the configuration with the token in encrypted form, and send the key for it to each new team member.
- **D.** Commit the configuration with a token of a shared service account, which has only the rights that the team needs.

<details><summary>Answer</summary>

**A.** Share the configuration and never the credential. Each person supplies their own secret at run time.

- **A** (right): Everyone shares the same connection, no secret is committed, and each change carries the developer's own identity.
- **B** (wrong): This protects the tokens, but it is the manual guide that the team wants to avoid.
- **C** (wrong): All members would act under one identity, and a shared key has to be replaced whenever someone leaves.
- **D** (wrong): A secret would still sit in the repository, and the tracker would show the same account for every change.

Domain 7, Developer Productivity and Operational Enablement: Packaging and distributing Claude Code workflows

</details>


### Question 65

A travel publisher's Claude service turns a 2,000-token brief into a 3,000-token city guide. Output tokens cost five times as much as input tokens. To lower the bill, the team spent two weeks shortening the brief by 30%, and the bill fell by about 4%. Editors say that they cut around 1,000 tokens from most guides, mainly introductions and repeated tips. The quality of the parts they keep is good, and the guides are needed within the hour. What should the team do next?

**Select one.**

- **A.** Move the work to a smaller model tier, which charges a lower price for both the input and the output tokens.
- **B.** Cache the brief, which reduces the price of input tokens that are sent to the model more than once.
- **C.** Specify the sections and the length of a guide, without the introductions and repeated tips.
- **D.** Shorten the brief by another 30%, given that the first reduction lowered the bill and did no harm to the quality.

<details><summary>Answer</summary>

**C.** Weigh tokens by price before you cut. Output often dominates the bill even when the input looks long.

- **A** (wrong): It might save more, but the quality of the kept parts is good, and nothing shows that a smaller tier would hold it.
- **B** (wrong): Each brief is different and used once, and the input is a small part of the bill.
- **C** (right): 3,000 output tokens at five times the price are about 91% of the cost. A third of them are thrown away.
- **D** (wrong): Input makes up about 9% of the cost. A second cut would save even less than the first.

Domain 2, Claude Models, Prompting, and Context Engineering: Context composition and token economics

</details>


### Question 66

A company builds a documentation agent with the Claude Agent SDK. The agent has tools for reading, writing and editing files, but no shell. There are two requirements. Files in the folder "legal" must never be changed, not even for a moment, because a publishing service reads them continuously. Every other file that the agent changes must be in the house format at the end, which a formatting program can produce in less than a second. Both must hold even if the model overlooks an instruction. Which two configurations meet the requirements?

**Select two.**

- **A.** A PostToolUse hook for the write and edit tools, which restores files in the folder "legal" from a backup copy.
- **B.** A paragraph in the system prompt that explains the two requirements and gives the reasons for each of them.
- **C.** A subagent for all write operations, whose description says that it works in accordance with the house format.
- **D.** A PreToolUse hook for the write and edit tools, which denies the call if the path lies in the folder "legal".
- **E.** A PostToolUse hook for the write and edit tools, which runs the formatting program on the file that was changed.

<details><summary>Answer</summary>

**D, E.** Prevent with PreToolUse, and process afterwards with PostToolUse. An instruction is neither.

- **A** (wrong): The file would be changed for a moment, and the publishing service could read it then.
- **B** (wrong): The requirements must hold even if the model overlooks an instruction.
- **C** (wrong): A description guides when a subagent is used. It neither formats a file nor enforces a rule.
- **D** (right): It runs before the change and decides in code, so the file is never altered.
- **E** (right): The formatting needs the finished file. The hook runs after each change, without relying on the model.

Domain 7, Developer Productivity and Operational Enablement: Agent SDK and Claude Code configuration

</details>


### Question 67

A city's agent sorts about 1,000 citizen letters every night and assigns each one to an office. In November, 1,900 letters were found unassigned. On three nights, the agent had stopped after about 400 letters and ended with the message "All letters have been processed." On one night, the scheduler had not started the agent at all. The dashboard showed normal values throughout: error rate, latency and tokens per call, as well as a quality score from a daily sample of the assigned letters. Which two monitoring measures would have revealed these failures the next morning?

**Select two.**

- **A.** A comparison of the number of letters received with the number assigned, with an alert for any difference.
- **B.** An alert that goes off when the agent's final message does not contain a confirmation that all letters are done.
- **C.** Lower thresholds for the error rate and the latency per call, which give a warning at smaller deviations.
- **D.** A larger daily sample for the quality score, with letters taken from each of the offices they were assigned to.
- **E.** An alert when no completed run has been recorded by a fixed time in the morning, sent by a separate service.

<details><summary>Answer</summary>

**A, E.** Monitor what should have happened. Missing work leaves no errors behind.

- **A** (right): It checks the result against an independent count, so an early stop is visible no matter what the agent's last message says.
- **B** (wrong): The agent wrote exactly this confirmation on the nights when it stopped early.
- **C** (wrong): The calls that took place were normal. Missing calls produce neither errors nor latency.
- **D** (wrong): The sample is drawn from assigned letters. Letters that were never assigned can't appear in it.
- **E** (right): A run that doesn't start sends no data. Its absence has to be noticed by something outside the agent.

Domain 3, Integration: Instrumentation and monitoring gaps

</details>


### Question 68

An insurance portal extracts data from uploaded forms. Users wait 11 seconds at the 95th percentile, and the target is 7. The trace of a typical request shows 5.5 seconds in a virus scan that runs before the call to Claude, 1 second of input processing, 3.5 seconds of generation and 1 second for saving. The scan is mandatory before a file is stored, but the security team confirms that extraction may run on an unscanned file in an isolated service. Which change should the team make?

**Select one.**

- **A.** Move the extraction to a faster model tier, which is expected to halve the time that generation takes.
- **B.** Run the scan and the extraction at the same time, and save the result only when the scan has passed the file.
- **C.** Cache the instructions and the form templates, which removes most of the time for processing the input.
- **D.** Stream the extracted fields to the page, so that users see the first of them before the last one is ready.

<details><summary>Answer</summary>

**B.** Read the trace before you tune the model. The largest block of time may lie outside the Claude call.

- **A** (wrong): It saves about 1.75 seconds and leaves the total above 9 seconds.
- **B** (right): The two steps overlap, so the total falls to about 6.5 seconds, and nothing is stored before the scan has passed.
- **C** (wrong): At most 1 second can be saved here, so the total would remain at about 10 seconds.
- **D** (wrong): The first field would still appear only after the scan, and the complete result would arrive as late as before.

Domain 3, Integration: Relieving the binding performance constraint

</details>


### Question 69

A streaming service tested its account agent with 700 conversations before launch. A judge read each conversation and rated the agent's answers as correct, polite and complete in 96% of cases. After launch, 4% of customers who had been told "Your subscription is now cancelled" were charged again. The logs show that in these cases the cancellation tool had returned "pending confirmation", or had not been called at all. The test environment contains a working copy of the subscription system. Which addition to the evaluation would have revealed the failure before launch?

**Select one.**

- **A.** A second judge of a different model family, which rates the same conversations for correctness and completeness.
- **B.** A larger set of conversations, with more customers who express their wish to cancel in unusual, indirect or contradictory words.
- **C.** A check of the subscription's status in the test system after each conversation, compared with what the customer wanted.
- **D.** A limit for the response time of the cancellation tool, with a failed test when the limit has been exceeded.

<details><summary>Answer</summary>

**C.** Grade an agent that acts by the state it leaves behind, and not by its closing message.

- **A** (wrong): Both judges would read the same convincing sentence. The transcript doesn't show that the cancellation is missing.
- **B** (wrong): The agent understood the wish. More conversations graded by the same method would again look correct.
- **C** (right): The task is a change in a system, so the grade has to rest on the resulting state and not on what the agent says about it.
- **D** (wrong): The tool answered or was never called. Its speed is not the problem.

Domain 4, Evaluation, Testing, and Optimization: Evaluation coverage gaps

</details>


### Question 70

An online marketplace uses Claude in two places. It drafts product descriptions for new listings, and a moderator approves each one before it goes live; moderators change about 2% of them, usually a word or two, and sellers can edit a live description at any time. Claude also suspends seller accounts that it judges fraudulent, with no human step. A suspension freezes the seller's payouts, and 9% were overturned on appeal last quarter after an average of 11 days. The moderation team has no spare capacity. How should the marketplace reassign the work?

**Select one.**

- **A.** Publish descriptions with spot checks, and have moderators decide suspensions from evidence that Claude assembles.
- **B.** Have moderators approve both descriptions and suspensions, with descriptions handled in batches of 50 to save time.
- **C.** Keep both processes as they are and shorten the appeal period from 11 days to 3 by hiring two specialists for appeals.
- **D.** Publish descriptions with spot checks, and have Claude suspend accounts when its stated confidence exceeds 95%.

<details><summary>Answer</summary>

**A.** Place scarce human review by stakes and reversibility, even if that means removing it from somewhere else.

- **A** (right): Descriptions are low-stakes and editable, so sampling is enough. Suspensions freeze income and are often wrong, so that is where the scarce human judgment belongs.
- **B** (wrong): The team has no spare capacity, and batch approval of descriptions that need almost no changes still uses it up.
- **C** (wrong): Faster appeals reduce the harm after the fact. Wrongly frozen payouts would still happen first, and the moderators would keep approving low-stakes text.
- **D** (wrong): The first half is right. Self-reported confidence is a weak gate for an action that freezes a seller's income, and nobody would be accountable for it.

Domain 1, Solution Design and Architecture: Task delegation between Claude and humans

</details>
