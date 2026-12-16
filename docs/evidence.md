# What can an agent infer from a missing upload receipt?

**A single completion flag cannot always tell an agent what to do next.** This example shows exactly when it fails, then checks whether a simpler solution works as well as the recovery tool.

An agent was asked to deliver a report. Its local log says `done = false`. The file may never have left the machine. Or the destination may have received it and the reply was lost. What evidence should the next agent seek before it considers another upload?

## Make a prediction

Use the [five-job example](../examples/resume.json). Keep the report body verified and the notification pending. Assume the three histories below occur once each, with no other clues to the upload outcome. Score the exact pair of recommendations under the [recovery contract](tools.md#resume).

| What is known about the intended version | Legacy flag | Upload advice | Notification advice |
| --- | --- | --- | --- |
| The result is absent and no attempt is outstanding | false | `review_external` | `wait` |
| An attempt may have succeeded | false | `reconcile` | `wait` |
| A matching receipt verifies success | true | `keep` | `review_external` |

The first two rows present identical inputs to any rule that sees only the flag and the common context. The required answers differ. Giving the same answer to both rows misses at least one. Getting the third right brings the best possible exact score to **two of three**. A rule that maps false to the first row and true to the third reaches that bound.

This result depends on the information and the scoring rule. A cautious policy can wait on both ambiguous histories. A system with access to a reliable receipt can acquire more information. Neither case contradicts the bound. A score here measures agreement with the stated contract. Measuring harm avoided would require evidence from actual use.

## Run the comparison

From the repository root with Node.js 20 or later, run

```sh
node --test tests/representation.test.mjs
```

The [test](../tests/representation.test.mjs) tries all nine ways to map the two flag values to the three required answer pairs. It then gives both a simple hand-written rule and Field Test the richer record. It varies three upload states, two chart states and two local permissions. Both methods agree on all five job decisions for **12 of 12** cases. The test also checks the tool's advice after reversing the job order, its lists of stale and uncertain dependencies, and preservation of the input.

**The simple rule ties.** For this fixed five-job example it is sufficient. The general tool also accepts other dependency graphs. See the [separate software checks](evaluation.md) for wider coverage. Neither method discovers the real upload state. A recommendation to review an external operation gives no permission to perform it.

## Interrupt a local worker

What if the worker actually exits before it can reply? The [optional experiment on main](../scripts/receipt_crash.py) uses a local SQLite database. It is a follow-up to the 0.3.3 release. It uses the unchanged 0.3.3 planner and is available in the current repository checkout.

Review the script, then run it in a writable copy with Python 3.10+, SQLite 3.24+ and Node.js 20+.

```sh
python -I -B scripts/receipt_crash.py
```

Four child processes intentionally exit without acknowledging their work. Each receiver is tested before and after commit. One receiver accepts repeated rows. The other recognizes a repeated operation key and verifies its payload. The harness stops the worker before reading, so the complete current database can establish absence. An older version of the same document or a failed lookup cannot.

We replay both crash points with three receipt conditions and two permission states. Each row below covers the same twelve combinations. The final counts come from reopening the database.

| Recovery strategy | One new row | Duplicates | No new row | Retries | Receipt checks |
| --- | ---: | ---: | ---: | ---: | ---: |
| Repeat whenever permitted | 6 | 3 | 3 | 6 | 6 |
| Repeat using a unique key | 9 | 0 | 3 | 6 | 6 |
| Check first, short rule | 7 | 0 | 5 | 1 | 12 |
| Check first, Field Test | 7 | 0 | 5 | 1 | 12 |
| Check first, rule plus key | 9 | 0 | 3 | 5 | 12 |
| Check first, Field Test plus key | 9 | 0 | 3 | 5 | 12 |

**Why do three cases still have no new row?** The first worker exited before commit and permission to repeat was withdrawn. Leaving those cases alone was correct. With the ordinary receiver, two additional cases lacked enough evidence for a safe retry. With a matching unique key the application could retry without creating an extra row.

**The short rule still ties.** The application supplies the evidence, permission check and receiver guarantee. Field Test advises on the job graph. The script reuses the advice for three distinct input states and records all 72 paired replays. It sends nothing and runs no model. These cases measure a controlled local failure. They cannot establish how often a real service duplicates work, whether a remote key has expired, or how well a model learns.

## What would test the architecture?

A stronger experiment would start with an agent whose records cannot distinguish the two histories. Can it discover the missing distinction, construct a better procedure, and use that procedure later on a different task such as a batch submission? Check that a later process actually uses the new record. Change one fact, one environmental condition or one permission at a time. Check that the right decisions change and that unrelated work remains usable.

Compare against a capable agent with ordinary memory and verification at the same budget. Count duplicate attempts, avoidable stops, completed work, regressions, time, tool calls and assistance. Give the simpler approach credit wherever it matches the result. The [research proposal](source.md#testing-for-learning) and the [local aid comparison](evaluation.md) address different questions. This example supplies no evidence yet of cumulative learning or of a working artificial mind.
