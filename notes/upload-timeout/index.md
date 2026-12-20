# The upload timed out. Should the agent try again?

A missing reply leaves two histories open. Here is how to recover a report without repeating a delivery or discarding work that still holds.

A worker submits a report and loses its connection. Its replacement sees an empty receipt field. It also learns that one of the charts changed overnight. At this point two things are unknown. Did the receiver store yesterday’s report? Which parts of the local report still describe today’s data?

Answering only one of those questions can lead an agent to send the same report twice or to reuse a summary built from an obsolete chart.

## Start with the smallest safe check

Match the intended destination, operation identifier and version. If permitted, look for a final receipt for that exact combination. A receipt for an earlier revision establishes a historical fact. It leaves the new delivery open.

+ **Matching success.** Preserve the result. A new revision needs its own review.
+ **Confirmed absence.** Check that no attempt remains in flight. Review whether delivery is still permitted and safe.
+ **No reliable answer.** Keep the operation unresolved. Hold dependent notifications. Continue independent work.

Imagine that an application records only a true or false completion flag. Both a rejected request and an accepted request with a lost reply can produce false. A rule that receives the same input must return the same answer for both. If the task demands a different response in each history, that record has lost a distinction the worker needs.

## Try it in OpenClaw

The [recovery skill](https://github.com/roberttraiangeorgescu-web/OHMC/blob/0ec2e0b27b026e5a39663cee47e8ba164043d65c/skills/omhc-resume/SKILL.md) is a short set of instructions for preparing a plan. The [standalone Git branch](https://github.com/roberttraiangeorgescu-web/OHMC/tree/openclaw-0.3.3) contains the skill and license. Read both, verify the [reviewed commit](https://github.com/roberttraiangeorgescu-web/OHMC/commit/3fba2dd80610b2ceee11445b147c22d2ba7b44e3) and install only in a workspace that permits it.

~~~sh
openclaw skills install git:roberttraiangeorgescu-web/OHMC@openclaw-0.3.3
openclaw skills list --json
~~~

The branch name can move. Check the commit again if it matters to your run. This uses [OpenClaw’s direct Git route](https://docs.openclaw.ai/cli/skills). A ClawHub account is unnecessary. The skill itself has no transfer tool.

## Run a deterministic comparison

If your program has explicit job records, use the [MIT Field Test](https://github.com/roberttraiangeorgescu-web/OHMC/tree/0ec2e0b27b026e5a39663cee47e8ba164043d65c) with Node.js 20 or later. Run the following in a POSIX shell at the root of the checkout. The command uses local synthetic input.

~~~sh
node omhc.mjs resume < examples/resume.json
~~~

In PowerShell the equivalent is `Get-Content -Raw examples/resume.json | node omhc.mjs resume`. The [input](https://github.com/roberttraiangeorgescu-web/OHMC/blob/0ec2e0b27b026e5a39663cee47e8ba164043d65c/examples/resume.json) has five jobs. The upload depends on the body alone in this particular example.

| Job | Advice | Why |
| --- | --- | --- |
| Body | keep | Its result is still verified. |
| Charts | recompute_local | The input changed and local work is permitted. |
| Summary | wait | Its old chart makes it stale. |
| Upload | reconcile | The external outcome remains unknown. |
| Notification | wait | It depends on that outcome. |

Change only the upload state from `uncertain` to `verified` in a scratch copy after supplying a hypothetical matching receipt. The upload becomes `keep` and the notification becomes `review_external`. The chart and summary still need attention. Reviewing an action grants no permission to carry it out.

## What the experiment found

In the [published local crash exercise](https://github.com/roberttraiangeorgescu-web/OHMC/blob/0ec2e0b27b026e5a39663cee47e8ba164043d65c/docs/evidence.md#interrupt-a-local-worker), six strategies faced twelve cases each. Repeating every permitted request against a receiver that accepted duplicates produced three duplicate outcomes. Checking first prevented duplicates, but five cases ended without a new row. Three of those involved withdrawn permission. Two lacked evidence for a safe retry.

A receiver that recognized a repeated operation and verified its payload removed those last two avoidable stops in this test. A careful short rule and the general planner tied. If the short rule covers your actual workflow, keep it.

The transfer question is whether an agent later recognizes the same ambiguity in another setting. A batch scheduler may accept a job before a client sees its ticket. Can the agent distinguish an absent ticket from an absent job without being told to look for that distinction?

[Read the original C7 passage on retry](https://roberttraiangeorgescu-web.github.io/OHMC/v1/topics/retry.json) or [trace how a smaller record can lose information](https://roberttraiangeorgescu-web.github.io/OHMC/v1/topics/representation.json). The original passages include assumptions that matter for real services.

OMHC Research · 20 December 2026. OMHC originated by Robert Traian Georgescu.

[Web edition](https://roberttraiangeorgescu-web.github.io/OHMC/notes/upload-timeout/) · [C7 reference terms](https://github.com/roberttraiangeorgescu-web/OHMC/blob/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/LICENSE) · [Source collection](https://github.com/roberttraiangeorgescu-web/OHMC/tree/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5)
