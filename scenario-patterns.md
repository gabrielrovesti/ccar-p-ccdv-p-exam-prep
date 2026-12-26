# Scenario patterns

What scenario questions on both exams tend to test, as "you see this, choose that". Generated with Claude from the official blueprints and the mocks in this repository. **Take the [original mocks](./original-mocks/) first**, because this page gives away their ideas.

## Agents and state

| You see | Choose | Trap |
| --- | --- | --- |
| Subtasks depend on each other's decisions | One agent in sequence; delegate only separable lookups | A critic or message passing between workers |
| Parallel workers save the same file | One output per worker, merged by the orchestrator | Telling workers to reread and repair |
| One worker fails or is slow | Keep finished results, retry only the failed part, set a time limit | Restarting everything |
| "Nothing found" may mean "could not search" | Separate statuses, with the gap shown in the output | Filling the gap with older or estimated data |
| Two workers resume the same session | A lease with a rising number; the store rejects the older one | A longer timeout |
| A release breaks paused runs | A schema version in each checkpoint, tested against old ones | Holding releases |
| An agent waits hours for a result | Save state, release the compute, resume on an event | Polling from an idle container |
| A step helps only one class of input | Route only that class through it | Removing it, or running it on everything |

## Approvals and responsibility

| You see | Choose | Trap |
| --- | --- | --- |
| The executed action differs from the approved one | Bind the approval to exact values, checked by the tool | A second approver reading the same summary |
| The approver reads the model's summary | Show the values from the source record | A shorter summary |
| A few items need approval and block the batch | Set them aside, continue, recheck the data on approval | Approving the batch in advance |
| Reviewers have no spare time | Review by consequence: people on irreversible cases, samples elsewhere | Equal review for everything |
| Tests written by the same model as the code | A person owns the expected results before the code exists | Coverage targets |

## Integration and reliability

| You see | Choose | Trap |
| --- | --- | --- |
| 429s below the rate limit after a jump in traffic | Ramp up in steps and queue early arrivals | Asking for a higher limit |
| Retries at several layers | Retry in one layer, with a cap on total retries | Adding jitter to every layer |
| The fallback has less quota than normal traffic | Admit critical requests first, degrade the rest | Failing over everything |
| A stream returns 200, then breaks | Finished only at the final stop event; validate tool arguments before running | Checking only the HTTP status |
| Batch discount with a hard deadline | Batch first, with a cutoff that still leaves time for real-time calls | "Most batches finish within an hour" |
| An MCP server accepts any company token | Check the token's audience and exchange it for the downstream API | Forwarding the same token |
| Sessions fail behind a load balancer | A shared store or stateless calls | Client retries |
| Two prompt versions mix in one conversation | Assign the whole conversation to one version | A larger test share |

## Retrieval and context

| You see | Choose | Trap |
| --- | --- | --- |
| The right chunk lacks the name used in the question | Add document and section context to each chunk before indexing | More chunks or a reranker |
| Values from the wrong table column | Keep headings with every group of rows | A stronger model |
| Permission filter leaves nothing | Filter inside the search | Retrieving more, then filtering |
| Old and current versions are both indexed | Store validity dates and filter on them | Asking the model to choose |
| A stable document fits in the context window | Put it all in a cached prefix | A complex search pipeline |
| Large tool results fill the context | Return the needed fields plus a reference to the full result | Caching, which lowers the price but not the size |
| Permissions change mid-conversation | Append a system message at the end | Editing the system prompt, which breaks the cache |
| A memory note contradicts policy | Read rules from the system of record; keep memory for experience | Dating the notes |

## Evaluation

| You see | Choose | Trap |
| --- | --- | --- |
| Repeated runs agree, but cases differ | More cases, one run each, compared pairwise | More repetitions |
| Good interim result on day two of a test | Finish the planned length | Stopping at p < 0.05 |
| Judge scores move while nothing else changed | Rescore stored answers, then pin the judge version | Reporting the gain |
| All criteria rise and fall together | One call per criterion | Averaging them |
| Human raters disagree with each other | Fix the criteria before calibrating a judge | A majority vote |
| The judge likes the answers, but the action failed | Check the final state in the target system | A second judge |
| Results depend on task order | A fresh starting state for each task | Fixing the order |
| A rare but important class | Recall on that class, plus the workload it creates | Overall accuracy |

## Monitoring and incidents

| You see | Choose | Trap |
| --- | --- | --- |
| Failures are all stored, successes are sampled | Weight by the sampling rate before computing a rate | Dividing the stored counts |
| Noisy alerts, but slow declines missed | Error-budget burn over a short and a long window | A higher threshold |
| Every dashboard is green, but work is missing | Compare items in with items out, and alert when no run completes | Trusting the agent's final message |
| Quality moved: service or users? | A fixed daily probe set, with versions logged | Scoring more live traffic |
| Rolling back is blocked by new data | Stop writes, convert the data, restore, then review those affected | Rolling back and ignoring the data |
| A provider outage with no end time | Say what is affected, the workaround and the next update time | Waiting, or guessing an end time |

## Security

| You see | Choose | Trap |
| --- | --- | --- |
| Data leaks through an image address | Load images only from approved hosts | Removing tools |
| Generated code can print a secret | Keep the secret in a proxy outside the container | Shorter token lifetime |
| A tool description changed after an update | Pin the version and review changes | A prompt rule |
| Allowed lookups, abnormal volume | A per-account limit in the tool, plus an alert | A second model |
| An answer cache shared between tenants | Put the verified tenant ID in the key | Trusting the retrieval filter |
| The agent writes its own audit log | The backend writes to an append-only store | Signing by the agent |
| An API key in a mobile app | Calls go through your server; revoke the key | Better encryption in the app |

## Sums worth practising

- **Cost per finished task** = model cost + failure rate × cost of handling a failure. The cheapest call is often not the cheapest result.
- **Cascade cost** = small model + escalation rate × large model. Compare it with one capable model at low effort.
- **Expected yearly loss** = frequency × impact.
- **Prompt size** = `input_tokens` + cache reads + cache writes. With caching on, `input_tokens` alone is only the uncached part.
- **Binding limit**: calculate requests, uncached input and output per minute separately. Cache reads usually do not count toward the input limit.
- **Two limits at once**: drop every option that breaks either one, then compare the rest.
