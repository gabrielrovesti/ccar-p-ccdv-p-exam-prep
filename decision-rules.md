# Decision rules from missed questions

Written in my own words from practice-test mistakes. The common thread: I picked something that reduced the problem instead of the option that removed its cause.

## CCAR-P

**Enforce centrally what teams can override locally.** (Domain 7)
If a team's own settings caused the breach, reviewing their prompts does not close the gap. Use managed settings to lock both the permission rules and the network boundary.

**"Usually finishes in time" does not meet a contract.** (Domain 1)
Batch jobs often finish within an hour but may take up to 24. With a hard deadline in hours, use real-time calls on the cheapest model that meets the quality target.

## CCDV-P

**Fix stale answers where the stale data lives.** (Domain 4)
If retrieval returns an outdated document with nothing marking it as outdated, no prompt can fix it. Remove it, or tag its status and filter.

**Remove static secrets instead of splitting them.** (Domain 7)
One key per repository improves attribution but creates more keys to leak. Workload identity federation gives each caller a short-lived identity.

**Roll back first, then debug.** (Domain 4)
When a release is causing harm and the previous version is one step away, restore it. An untested fix is a second risky release.

**Shadow before you gate.** (Domain 8)
An AI reviewer earns blocking power by being compared with human reviews. Dismissal rates and author feedback do not measure that.

**On imbalanced data, ignore overall agreement.** (Domain 5)
If 90% of cases are good, a judge that approves everything scores 90%. Report how many bad cases it catches (recall) and how many of its rejections are right (precision).

## Quick check before answering

- Does this option remove the cause, or only watch it, spread it or warn about it?
- Does it still hold in the worst case, not just the usual one?
- Is authority being granted before there is evidence?
