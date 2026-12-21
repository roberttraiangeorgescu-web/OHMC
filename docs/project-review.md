# Did OMHC help on this project?

Two reviews of the same batch left two errors in 300 seconds and one error in 350 seconds. Which was better? The second review traded 50 seconds for one fewer error. The record keeps both numbers. Calling that a win would require a value judgment we did not specify in advance.

This synthetic example illustrates a small, **optional** local comparison. It is separate from the [controlled Field Test study](evaluation.md). No account, registration, reporting or external service is involved. The [C7 document skill](https://roberttraiangeorgescu-web.github.io/OHMC/c7/#review) works without this helper.

## Try it locally

Use a reviewed checkout, Python 3.10 or later and a private local parent directory you control. The example uses a fresh sibling of the checkout. Choose another location if the parent is public, shared, synced or unsuitable. The helper uses only the standard library. Run each line separately from the repository root.

```sh
python -I -B scripts/project_review.py begin ../demo-17-review docs/review/project-before.json
python -I -B scripts/project_review.py status ../demo-17-review
python -I -B scripts/project_review.py finish ../demo-17-review docs/review/project-after.json
python -I -B scripts/project_review.py status ../demo-17-review
python -I -B scripts/project_review.py check ../demo-17-review/review.json
```

The first two calls return `pending`. The last three return `closed`, `inconclusive` and `tradeoff`. See the [complete synthetic record](review/project-review.json). The two input files use the definitions `before` and `after` in the [JSON schema](project-review.schema.json). Use `-` as the input file to read JSON from standard input.

## Integrate with an agent host

Leave the feature off unless the user requests it or the operator has explicitly enabled it. The skill installs no callback. A host that needs reliable recall can put the following calls in its own project lifecycle. The agent's conversational memory is unnecessary.

| Event | Host action |
| --- | --- |
| Start | Before applying C7, freeze one [baseline](review/project-before.json) and call `begin`. Retain the returned digest and private directory with the project. |
| Pause or resume | Keep a paused review pending. On resume, call `status` on that same directory. Check the digest against the one retained at start. Read the local baseline when needed. A closed record needs no further work. |
| Completion, failure or cancellation | Have one designated project coordinator gather the final checks and total cost. Supply an [after observation](review/project-after.json) to `finish` using the original digest. Include failed and stopped attempts. |
| Review | Use `status` to validate the pair. Use `check` to recompute a single record. The summary contains only the state, baseline digest, outcome and reason. |

No host events are registered here. If the host cannot keep state, use the [short manual procedure](https://roberttraiangeorgescu-web.github.io/OHMC/c7/#review) in the current context. Never claim a remembered baseline you cannot verify. Keep project files private. No outside process needs them to use C7.

## Collect comparable observations

- Pick a nonnegative integer metric and its direction. Choose the smallest meaningful unit in advance. Use one cost unit and a common positive budget per method. Count setup, calls, coordination, independent checks and rework. Sum across all workers. Avoid counting shared costs twice.
- Use the same input version, acceptance test, operating conditions, allowed tools and budget. Keep the two attempts independent. A record of a forecast (`estimate`) or an unavailable baseline cannot establish improvement. Set unknown numbers to `null`, never zero by assumption. If no extra comparison is authorized, do not run one.
- Use short opaque identifiers. The `conditions` label identifies the task version, acceptance criteria, configuration and resource limits. Record which baseline method was used. Keep the exact method versions, evidence and checks privately under those identifiers. Include no names, credentials, raw prompts or customer records.
- Set `verified` only after independently checking both outcomes and costs. Set `comparable` only when the comparison remains fair. When conditions change, retain the original baseline, record the change and preserve the uncertainty. Use a new directory for a new comparison.

## Interpret the result

| Comparison | Result |
| --- | --- |
| Better measured quality at equal or lower cost, or equal quality at lower cost | `positive` |
| Equal quality and cost | `neutral` |
| Worse measured quality at equal or higher cost, or equal quality at higher cost | `negative` |
| Trade-off, changed conditions, missing evidence, forecast, incomplete data, exceeded budget, failure or cancellation | `inconclusive` |

This is a deterministic description of supplied observations. It cannot verify that evidence is genuine or prove causation. The result is a project observation. Claims about a wider advantage need independent matched trials and an analysis of uncertainty. Preserve neutral and negative results alongside positive ones.

## Integrity and recovery

The [helper](../scripts/project_review.py) creates a new directory and writes `before.json` once. Closing the review adds `review.json`. Both files conform to `omhc-project-review/1`. Replaying identical input returns the saved state. A conflicting submission fails without replacing either file. Use a trusted local filesystem that supports hard links for exclusive publication. The helper never searches other projects, schedules a job or sends data.

For interoperable records, use UTF-8 JSON with unique keys, ASCII labels and nonnegative integer literals up to 9,007,199,254,740,991. Inputs are limited to 16 KiB. Hash only the `before` object using SHA-256 over compact JSON with keys sorted recursively, no whitespace outside strings and no final newline. Use lowercase hexadecimal. The restricted value types avoid floating point and string escaping ambiguities. The schema checks shape. The helper checks pairing, digest and classification.

Success returns exit code 0. Invalid, missing, conflicting or unreadable records return code 2. Stop the review on error and retain the evidence. Never silently replace a lost baseline. After an interrupted write, check the saved state before retrying. The digest detects mismatches. It cannot authenticate when the baseline was collected. Protect the original digest separately if provenance matters. The owner chooses retention and deletion.
