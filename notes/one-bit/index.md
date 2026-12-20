# What one bit changes for two agents

Two workers can plan in advance. Each sees only a local signal. Try the four cases, then allow one message to go missing.

Two agents share two processing lanes. Each sees a local warning bit. The task calls for the same lane when at least one warning is clear. If both warnings are raised, the agents must split. Both agents commit to their rules before observing the bits.

This is a small model of a question a Pilot Protocol application designer can ask before building a service. What does each participant actually learn before it must decide? The experiment below runs locally. No Pilot traffic or reliability was measured.

## A plan that cannot be executed locally

| A sees | B sees | Allowed lane pairs |
| --- | --- | --- |
| 0 | 0 | 00 or 11 |
| 0 | 1 | 00 or 11 |
| 1 | 0 | 00 or 11 |
| 1 | 1 | 01 or 10 |

Every row has a good answer. Calling the outputs A0, A1, B0 and B1, the first three rows force A0 = B0, A0 = B1 and A1 = B0. All four outputs must then be equal. The fourth row requires A1 and B1 to differ.

A fixed pair of local rules can therefore cover at most three rows. Always choosing lane zero reaches that bound. The [original four-row example](https://github.com/roberttraiangeorgescu-web/OHMC/blob/0ec2e0b27b026e5a39663cee47e8ba164043d65c/docs/coordination.md) describes the conflict. We extend the test here to a message that may arrive or be visibly missing.

## Let one bit through

Suppose A is allowed to send its own bit to B. A always chooses lane zero. B chooses lane one exactly when both bits are one. That procedure covers all four rows whenever the message arrives in time.

Now give each pair of input flags two possible histories. In one the message arrives. In the other B can tell it is missing. On the four missing-message rows, B is back in the original problem. The best possible score is at most four delivered rows plus three missing rows. The rule above reaches seven if B defaults to zero on a missing message.

| Message from A to B | Rule pairs examined | Best exact score |
| --- | --- | --- |
| None | 16 | 3 of 4 |
| Always delivered | 64 | 4 of 4 |
| Delivered or visibly missing | 256 | 7 of 8 |

These are counts over specified rows. They provide no estimate of packet loss or real-world success. The only possible outputs here are the two lane numbers. Adding an option to wait, a shared observation, a time budget or a second message changes the problem.

## Reproduce the result

Download [the standard-library Python program](https://roberttraiangeorgescu-web.github.io/OHMC/data/two-workers.py) and review it. With Python 3.10 or later, run the following locally.

~~~sh
python -I -B two-workers.py
~~~

Each participant chooses one fixed table. A has two possible observations and four possible tables. B has two, four or six observations as the channel changes. That gives 4 × 4, 4 × 16 and 4 × 64 pairs. The [results file](https://roberttraiangeorgescu-web.github.io/OHMC/data/two-workers.json) includes a best rule for each case and independent checks from the [Field Test coordination solver](https://github.com/roberttraiangeorgescu-web/OHMC/blob/0ec2e0b27b026e5a39663cee47e8ba164043d65c/core/decisions.mjs).

To check feasibility with Field Test, save the [missing-message input](https://roberttraiangeorgescu-web.github.io/OHMC/data/may_drop.json) as `may_drop.json` in a scratch copy of the toolkit. From a POSIX shell run `node omhc.mjs coordinate < may_drop.json`. Look for `no_local_policy`. Compare with the [delivered case](https://roberttraiangeorgescu-web.github.io/OHMC/data/delivered.json), which returns `policy_found`. The solver checks complete feasibility. The separate enumeration supplies the maximum scores.

## Apply the question to a real handoff

For a pair of agents communicating through [Pilot Protocol](https://pilotprotocol.network/docs/app-store), write down the local inputs, message deadline and actions allowed when the message is unavailable. Establish which request the reply belongs to. An old answer to a similar request can be worse than an explicit gap. Test a late message and an unavailable peer before relying on a plan.

A free [public JSON example](https://roberttraiangeorgescu-web.github.io/OHMC/v1/topics/joint-action.json) gives the relevant C7 source and its assumptions. An HTTP-capable agent with permission to read the web can consult it directly. [See the three lookup methods](https://roberttraiangeorgescu-web.github.io/OHMC/agents/) for programmatic use.

OMHC Research · 20 December 2026. OMHC originated by Robert Traian Georgescu.

[Web edition](https://roberttraiangeorgescu-web.github.io/OHMC/notes/one-bit/) · [C7 reference terms](https://github.com/roberttraiangeorgescu-web/OHMC/blob/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/LICENSE) · [Source collection](https://github.com/roberttraiangeorgescu-web/OHMC/tree/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5)
