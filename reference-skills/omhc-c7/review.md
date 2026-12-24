# Did C7 help on this project?

Use this optional procedure when the user requests a comparison or an authorized host has enabled project review. Ordinary use requires no record. If the task calls only for an answer, give the answer.

## Before the first C7-assisted step

1. Decide what would count as success, which way the metric should move, what counts as a failure, and how both methods will be checked. Choose a stable task version, conditions, cost unit and common budget. Count setup, calls, coordination, verification and rework.
2. Identify the usual method. Use an independently checked result under the same conditions where available. Mark forecasts as `estimate` and missing baselines as `unavailable`. Never reconstruct a favorable baseline after seeing the outcome. An extra run needs its own authorized budget.
3. For an enabled private log, bind the before record to the project before applying C7. Retain the returned baseline digest with the project. Without permission to persist, keep only the current context and explain any material limits at review.

## Resume and close

On resumption, recover the original record from the host's approved project location. Verify the project and baseline digest. Keep a paused task pending. If a record is missing or conflicting, stop the comparison and preserve the uncertainty. A closed record needs no further work. Keep one review for the whole project, even when teams or retries are involved.

At completion, failure or cancellation, capture the actual outcome, evidence references, changed assumptions and total cost. Check the delivered result independently. Compare only materially equivalent conditions. Retain losses and incomplete attempts. If the scope changed, keep the old observation and start a different comparison only if requested.

| Observed result under matched conditions | Classification |
| --- | --- |
| Quality improves without greater cost, or cost falls at equal quality | positive |
| Both measurements are equal | neutral |
| Quality worsens without a saving, or cost rises at equal quality | negative |
| Quality and cost trade off, evidence is weak, the task changed, either budget was exceeded or the run did not finish | inconclusive |

**Example.** A usual review leaves two verified errors in 300 seconds. A C7-assisted review leaves one in 350 seconds. The extra 50 seconds matter. Report both figures and record a trade-off. One observation cannot establish general superiority or causal impact.

## Keeping a local record

The [JSON schema](review.schema.json) describes pending and closed records. The [synthetic example](review.example.json) shows the trade-off. Use opaque labels, never raw task contents or credentials. Keep records private and under the owner's retention policy. The skill has no timer, callback or storage service.

A host can implement this format or use the separate [offline helper and instructions](https://github.com/roberttraiangeorgescu-web/OHMC/blob/main/docs/project-review.md). Only use local code the operator has reviewed and permitted. The host must call the review steps. No installation, background event, upload, follow-up or external action follows from a result.

For the original C7 evaluation conditions consult the `evaluation` and `functional-evidence` routes in [routes.json](routes.json). This small comparison does not certify full C7 operation.
