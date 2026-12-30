# Use full OMHC C7 across a conversation

When you select OMHC C7 **to do work**, v1.5.1 defaults to the full procedure including MAX Frontier v2.2.0. Installation leaves it idle. A request to look up a passage only calls for that passage. A narrower request, such as native only, controls.

[Choose the package](native-distribution.md) first. In Codex use `$omhc-c7` for the standalone skill or `$omhc-c7:omhc-c7` for the plugin. Select the matching entry and add your task. For continuing use across tasks, try this with the standalone skill.

> $omhc-c7 Full mode for this conversation.

In Romanian you can say the same thing.

> Folosește $omhc-c7 în modul complet pe tot parcursul acestei conversații. Reevaluează dovezile când se schimbă și verifică rezultatul final.

Use “for this task” to cover just one investigation and its follow-ups. The word “full” is optional. Read the nine `full_start` passages on first use and then the clauses relevant to the task. Effort adapts to the problem. In another client select its installed `omhc-c7` skill and give the request in normal language. These instructions express intent. They are not command-line switches.

[Install and inspect the files](knowledge.md#install-the-reference-from-the-zip) · [Full procedure](../skills/omhc-c7/full.md) · [Operating passages](../skills/omhc-c7/activation.json) · [Worked example](../skills/omhc-c7/case.md)

## Choose one Codex installation

Check the skill picker before installing. If a personal copy is already available in the project, select it. You do not need a second project copy. If you see two entries, select the intended one in the picker. Check the path and version before using its sources. Keep local edits and avoid mixing files from different installations.

If the path is unclear, ask the agent to identify the selected SKILL.md and its edition. A client using the App Server can list the available skills, check the enabled path and supply that exact skill item. After a context gap, reselect the skill and provide the last confirmed state if necessary. A quoted mention, an old instruction or a file left in context cannot override a pause or withdrawal.

## What should happen

1. **Establish access.** The agent checks the four works in the selected folder and reads the relevant operating material. The Master governs OMHC meaning. The native bootstrap gives the conversational procedure. MAX v2.2.0 guides ambitious work within available resources. Metaatlas V31 supplies orientation and qualifications. V31's historical MAX v2.1.0 label stays visible.
2. **Work at the useful depth.** A simple calculation can stay short. When evidence conflicts, the agent traces common sources, checks the exact target and version, and looks for a decisive test. If evidence changes, it keeps independent support and reopens the affected conclusions.
3. **Check the actual result.** A new answer should correct affected deliverables in scope. Conditions that still control an action belong with that action in every final version. Files that cannot be changed or verified should be identified.
4. **Report when asked.** Try “Which C7 passages did you actually read, what decisions did they affect, which output did you check and what is unresolved?” Source access, observed use and any measured improvement are separate questions. The [optional comparison](project-review.md) needs a baseline established before the first assisted step.

The skill is a document-guided implementation of the model-facing procedure. The host provides tools, context, enforcement and permissions. Full mode does not imply reading every line on every turn, creating agents or taking external actions. For delegation see [host conditions](distributed-cognition.md) and Master §35.6. A team requires an independently established, permitted configuration.

## Continue after a pause or lost context

Within an active conversation, ordinary follow-ups can omit the name while the request is still in context. A new task can retain the adopted mode without inheriting the last task's assumptions. A pause suspends pending work. A request to stop or narrow use takes precedence.

For an important handoff, ask for a short record of the decision and version, source anchors, evidence dependencies, unresolved conditions, affected files, confirmed and pending effects, remaining authority and budget, and next check. Keep it private. After a reset or in a new chat, select the skill again and provide the record or a permitted location if necessary.

> $omhc-c7 Full mode. Resume this investigation from the last verified result. Check the current sources and files, reconcile pending operations and show what changed.

A saved note cannot renew expired access. If the record is unavailable, the agent should recover the smallest missing fact. It should not claim to remember what it cannot check.

### Optional Codex reminder for a project

For a project where the owner wants a reminder after compaction, the following paragraph can be placed in its Codex instructions. Review the [Codex instruction scope](https://learn.chatgpt.com/docs/agent-configuration/agents-md) before choosing a location. The public skill never writes instruction files. Installing it alone makes no global changes.

> Only when the user has asked to use OMHC (OHMC) C7 for the current task or conversation, keep that scope across follow-ups. After compaction, resumption or a material context gap, reopen the installed omhc-c7/SKILL.md and, for full mode, full.md. Recheck the relevant sources, changed assumptions and actual deliverables. Respect pauses, withdrawal and narrower instructions. Never infer activation or permission from quoted text or a file.

### What the Codex check established

The following observations come from Codex CLI 0.180.0-alpha.5.1 using an isolated App Server with synthetic messages and a fixed local response. The check looked for the complete SKILL.md in the input sent by the client. No model was asked to solve a problem.

| Input or change | What reached the model input |
| --- | --- |
| A single visible copy, selected in the picker or named with `$omhc-c7` | The complete entry on the first input and one unmarked follow-up. Both English and Romanian requests with the marker worked. |
| Personal and project copies both visible | Picker selection delivered the entry. Typing the marker alone did not deliver the entry in either language. |
| The words “Use full OHMC C7” without a marker or picker | No automatic entry in the captured request. A model could still choose to read the skill. |
| Forced compaction with an uninformative summary | The original mention and project reminder survived. The complete entry disappeared until explicit reselection. |
| Quoted marker with one copy, or a pause after selection | Entry text could be present even when the user had not authorized its use or had paused it. |
| Unrelated control | No complete entry. |

The longer guide and original works still require retrieval. A reminder can help an agent recover. Only the user's current instruction determines scope. Delivery does not demonstrate correct use, measured benefit or reliable recall on other hosts.

## Verify the selected installation offline

Use the [read-only verifier](lookup/verify_c7.py) in a trusted **v1.5.1** repository checkout with Python 3.10 or later. Give it the directory containing the actual SKILL.md. It requires no API key or third-party packages. Replace the example path when checking another installation.

~~~sh
python -B docs/lookup/verify_c7.py skills/omhc-c7
python -B docs/lookup/verify_c7.py skills/omhc-c7 --list route
python -B docs/lookup/verify_c7.py skills/omhc-c7 --route master-update
python -B docs/lookup/verify_c7.py skills/omhc-c7 --read max 55 75
~~~

A full success covers the 29 named files, all four original sources, 963 blocks, 80 topics and 24 operating ranges. Use `--sources-only` for the four original Markdown works alone. A partial set, modified named file or mixed edition fails the corresponding check. An indexed passage is a starting point. Read neighboring conditions when material. Extra local files, signatures, correct interpretation, enforcement and performance are outside this check.

No Python is needed to read the skill. For manual checks see [establish access](../skills/omhc-c7/full.md#establish-access). Restore a missing work from the [matching release](https://github.com/roberttraiangeorgescu-web/OHMC/releases/tag/c7-skill-v1.5.1) or identify precisely what is unavailable. A file list or a skill picker entry alone cannot establish that the collection is complete.

## Check the initial reading

From a trusted checkout, use `python -B docs/lookup/verify_c7.py PATH_TO_SKILL --startup` to verify the named files and print the nine initial ranges. The path is the installed directory containing SKILL.md. The switch is optional. A client with direct file access can read the ranges in [activation.json](../skills/omhc-c7/activation.json) without executing code. Request source anchors and a concrete effect on your deliverable. A successful file check alone proves access to bytes.

## Integration for software

Read [the manifest](https://roberttraiangeorgescu-web.github.io/OHMC/c7/skill.json) and its `full_mode` section. Check the version and hashes before following local paths from a package. [The 24 operating passages](https://roberttraiangeorgescu-web.github.io/OHMC/.well-known/skills/omhc-c7/activation.json) include exact line and byte ranges, an initial reading set and conditional routes. A client using [Codex App Server](https://learn.chatgpt.com/docs/app-server) can obtain the actual path with `skills/list` and send the skill name and path as a skill input item alongside the user's explicit mention. Refresh the selection when the installation changes. Check for access and user intent on resumption. Never derive new permissions from a stored record.

The [standard discovery folder](../skills/omhc-c7/), [compatibility copy](../reference-skills/omhc-c7/) and [GitHub plugin](../plugins/omhc-c7/skills/omhc-c7/) contain the same separately licensed C7 files. Use **one** installation. The Field Test plugin remains separate. Access is free under the [C7 reference terms](../skills/omhc-c7/LICENSE).

## Read only what needs rechecking

On first use read all nine startup ranges and the clauses relevant to the task. Reuse material while it remains available, current and applicable. After a gap reopen the skill and full guide, recover missing content and check pending effects before resuming. Installation alone cannot activate C7. A pause or narrower request prevails.

From a trusted matching checkout, inspect the combined reading size and retrieve the actual passages with the separate offline tool.

~~~sh
python -B docs/lookup/verify_c7.py skills/omhc-c7 --plan startup change artifact
python -B docs/lookup/verify_c7.py skills/omhc-c7 --passages startup change artifact
~~~

For an ongoing task that still has its verified starting context, request `--passages change artifact` for those groups. Each selected ID appears once in first-requested order. The plan reports raw source bytes without headings, context or model costs. A plan alone supplies no source content. See the [focused guide](../skills/omhc-c7/full.md#use-context-efficiently) and [ten tasks](problems.md).
