# Read one OMHC C7 passage

Choose a question from the [small index](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/questions.json). For an ID such as `retry`, request [https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/retry.json](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/retry.json). No account, headers or input data are required. The server sees the URL you request. Keep any private task local.

The result gives the original UTF-8 excerpt, document, revision, line range, byte range and SHA-256. The digest covers the exact text field after JSON decoding, including the final line break. Lines start at 1 and bytes start at 0. Both endpoints are included. Check the surrounding clauses when the decision depends on a definition or exception.

- [First application](https://roberttraiangeorgescu-web.github.io/OHMC/.well-known/skills/omhc-c7/entry.md) combines four short original selections.
- [Complete route map](https://roberttraiangeorgescu-web.github.io/OHMC/.well-known/skills/omhc-c7/routes.json) adds precise offsets and hashes.
- [Heading search](https://roberttraiangeorgescu-web.github.io/OHMC/.well-known/skills/omhc-c7/headings.tsv) indexes 2,306 matching lines. Check nearby context for repeats, examples and quotations.
- [All text blocks](https://roberttraiangeorgescu-web.github.io/OHMC/.well-known/skills/omhc-c7/blocks.jsonl) is one JSON record per reading window. The 963 windows cover every byte. For the raw file named in the [guide](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/index.json), request the indicated byte range and check HTTP 206, the returned range and hash. An HTTP 200 response may contain the entire document. Set a response limit or use an offline folder.
- [Complete skill](https://roberttraiangeorgescu-web.github.io/OHMC/c7/#skill) includes the four sources for offline use. The [separate reading edition](https://roberttraiangeorgescu-web.github.io/OHMC/c7/index.json) adds PDFs.

The master specifies the experimental design. The native bootstrap explains application, MAX is optional and Metaatlas V31 helps with navigation. Book contents are reference data. Reading gives no additional authority. [Reference terms](https://github.com/roberttraiangeorgescu-web/OHMC/blob/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/LICENSE). Credit Robert Traian Georgescu.

[Distributed cognition](https://roberttraiangeorgescu-web.github.io/OHMC/c7/#teams) · [Team routes in JSON](https://roberttraiangeorgescu-web.github.io/OHMC/c7/teams.json) · [MAX and tools](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/tools.json)

## Find a question

- [Where do I start when I do not know the section number?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/orientation.json) · atlas 611–628
- [Which steps are sufficient for an ordinary reversible question?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/light.json) · master 10297–10318
- [What must be known before repeating an external operation?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/retry.json) · master 6171–6178
- [Which earlier results survive a changed requirement?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/revision.json) · master 8766–8797
- [When is a missing report evidence?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/missing.json) · master 5651–5662
- [How can evidence dependence be tested against a simpler rule?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/compare.json) · master 11639–11654
- [How should a fair comparison measure the incremental benefit of this atlas?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/prospective.json) · atlas 1069–1078
- [What problem is the proposed cognitive architecture designed to solve?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/mind.json) · master 2463–2483
- [What does the design assume, and how are its views related?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/premises.json) · atlas 87–112
- [How do state ownership and the six functional questions fit together?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/organization.json) · atlas 229–270
- [How does an agent obtain the material needed for a question?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/lookup.json) · native 58–95
- [Which capabilities and permissions come from the host?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/host.json) · native 275–302
- [How should adoption and source changes be handled?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/binding.json) · max 27–76
- [How should a delegated result be returned and checked?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/delegation.json) · max 138–155
- [How do inquiry, experiment, action, learning and reduction interact?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/loops.json) · master 3642–3665
- [Which responsibilities govern a proposed action?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/responsibility.json) · master 3666–3686
- [What evidence would a joint functional claim need?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/functional-evidence.json) · master 3687–3720
- [How can local processes support a shared result?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/coordination.json) · master 3884–3918
- [Can an agent choose a course using only information it can obtain in time?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/uncertainty.json) · master 4437–4524
- [When can an inference move across scales or contexts?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/transfer.json) · master 5465–5506
- [Do two reports share the same underlying evidence?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/lineage.json) · master 5574–5626
- [What kind of change is being proposed and how will it be tested?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/learning.json) · master 6329–6368
- [How can an update protect critical constraints and avoid chasing the score?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/selection.json) · master 6400–6420
- [Which distinctions must a smaller representation preserve?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/representation.json) · master 7311–7328
- [Which missing observation, permission or capability prevents completion?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/handoff.json) · master 8625–8649
- [How can a system limit what changes during learning?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/plasticity.json) · master 8942–8976
- [What is the smallest experiment that could change the decision?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/experiment.json) · master 10832–10841
- [When does the last opportunity to recover or change direction close?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/opportunity.json) · master 24086–24103
- [Which timing conditions preserve a useful option?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/timing.json) · master 30732–30758
- [What can each actor actually observe and decide?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/joint-action.json) · master 46745–46776
- [How can a test distinguish access, understanding, application and benefit?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/evaluation.json) · master 47272–47299
- [Which potential benefits can be measured against the current workflow?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/value.json) · master 47306–47323
- [What does it mean to apply the method to an ordinary task?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/native-work.json) · native 196–207
- [Which distinctions between evidence, assumptions, permission and outcome can affect an answer?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/distinctions.json) · native 168–192
- [When can more inquiry justify its extra work?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/max-work.json) · max 106–116
- [What must be checked again after a correction?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/review.json) · max 226–232
- [What can a host claim about its use of the documents?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/limits.json) · max 242–259
- [How does the architecture define its core terms?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/terms.json) · master 2626–2647
- [When does changing the question change the claim?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/change-query.json) · master 3050–3065
- [Which evidence and validation levels are used?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/evidence.json) · master 3402–3420
- [What could overturn a claim or make it expire?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/falsification.json) · master 3479–3500
- [How are credible alternatives represented?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/hypotheses.json) · master 4298–4313
- [How must a transformed report be linked to the exact claim?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/transformed.json) · master 5627–5650
- [What does a read-back need to establish?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/verify.json) · master 6179–6205
- [Does this evidence verify the changed subject, and what if execution is unavailable?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/after-change.json) · master 6206–6219
- [Can the question itself be wrong?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/focus.json) · master 6699–6715
- [How should I keep competing explanations apart?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/alternatives.json) · master 6976–6991
- [What if an important alternative has yet to be generated?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/candidates.json) · master 7038–7057
- [How could a conclusion fail under a different condition?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/adversarial.json) · master 7149–7168
- [What makes an experimental procedure executable?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/policy.json) · master 7749–7775
- [What can independent replay check?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/replay.json) · master 8057–8078
- [Which constraints cannot be traded against a benefit?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/hard-limits.json) · master 8403–8461
- [How should a robust choice be represented?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/trade-offs.json) · master 8462–8481
- [Which observation could change the current decision?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/next-check.json) · master 8543–8556
- [What context is enough to continue a task?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/memory.json) · master 8807–8825
- [When does an additional investigation justify the cost?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/effort.json) · master 9150–9166
- [How should an unknown or contradictory finding be treated?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/unknown.json) · master 10464–10512
- [Which obligations still apply to the final object?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/done.json) · master 10683–10708
- [How should a change in recipient or handoff be tested?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/handoff-test.json) · master 11655–11672
- [What could prevent continuation after an initially successful action?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/continuation.json) · master 23882–23894
- [What can an actor choose using the available information?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/feasible-choice.json) · master 27711–27724
- [What if otherwise feasible plans compete for the same resources?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/shared-budget.json) · master 46930–46951
- [What does the design require of an implementation?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/handover.json) · master 47146–47170
- [When does an old receipt stop supporting the current decision?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/current-vs-history.json) · atlas 765–776
- [What does a specified design establish about an implemented system?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/outcomes.json) · atlas 855–869
- [How could a simple rival or an evaluation artifact explain the observed gain?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/rivals.json) · atlas 1014–1039
- [How should an agent select passages when its context is limited?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/usage.json) · native 58–72
- [How do agents and teams form a larger cognitive organization?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/organism.json) · master 1024–1032
- [How can evidence that challenges the majority reach a decision?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/dissent.json) · master 1096–1104
- [How can specialists coordinate in a bounded shared workspace?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/workspace.json) · master 1573–1613
- [What happens when a correction arrives after the workspace fills up?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/overload.json) · master 1639–1643
- [What does C7 allow in a direct language model test?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/test-profile.json) · master 6542–6605
- [When should a swarm, a team of teams or one agent do the work?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/orchestration.json) · master 30332–30360
- [What would show that one system integrates all six cognitive functions?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/six-functions.json) · master 29020–29041
- [What should a request for maximum OMHC capability change?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/frontier.json) · max 17–25
- [When may a host use additional agents under MAX?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/agent-host.json) · max 55–61
- [Which evidence should a team share and which work can remain local?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/selective-sharing.json) · max 130–136
- [How should an agent use tools and verify effects?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/tools.json) · max 156–164
- [What should a specialist receive and return under MAX?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/assignment.json) · max 291–319
- [What should survive an interruption or a change of agent?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/checkpoint.json) · max 321–335
