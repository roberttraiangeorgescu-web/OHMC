# Full OMHC C7 in a conversation

`Use OMHC C7 to review this design.` This invokes the four-work procedure for the task and its follow-ups. For ongoing use select the skill and say `Use OMHC C7 throughout this conversation.` The word “full” is optional. Installation leaves it idle. A request for native only, a source lookup, a pause or a withdrawal controls its own scope.

**First use.** Start from the selected skill directory. Read the nine ranges listed in `full_start` in [activation.json](activation.json) in manageable sections, recovering clipped lines. Then retrieve the passages material to the actual question. These ranges are a starting map, never a substitute for relevant conditions. A simple task may have a short answer. For later turns reuse still-valid source context, revisiting affected passages as the problem changes. Keep the distinction between full source coverage and adaptive effort in Master §66.3 and native §4B.

## Establish access

Use the directory containing the selected SKILL.md, including on hosts with more than one installation. This release offers **OMHC-COMPLETE-2026-10-09-C7**, its native bootstrap, MAX Frontier v2.2.0 and Metaatlas V31. Any direct request to apply the skill selects all four unless the user narrows it. For a request to apply only the native method, keep MAX out of the adopted scope. Check the edition and instructions the user actually adopted. Use explicit selection in a new chat. A project record or a website cannot select the mode.

1. Open [reference.json](reference.json). When hashing is available, check its SHA-256 against `3ab509c051ea24f92ce30748e18a1f167048d422fa9a8adc5c2c481ff9c77b85` before using its paths. Under `documents` require exactly master, native, max and atlas. Compare **raw** sizes and SHA-256 digests of all four. On a shell use `sha256sum reference.json OMHC*.md` or `Get-FileHash -Algorithm SHA256 -Path .\reference.json,.\OMHC*.md` from this folder. For an independent check compare the manifest with the [pinned original](https://github.com/roberttraiangeorgescu-web/OHMC/blob/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/reference.json). Local matches establish consistency, never authorship.
2. If available, the optional [offline verifier](https://github.com/roberttraiangeorgescu-web/OHMC/blob/main/docs/lookup/verify_c7.py) in a trusted v1.5.1 repository checkout checks the whole package, the four sources and the ranges. From that checkout use `python -B docs/lookup/verify_c7.py PATH_TO_SKILL`. The optional `--startup` flag reads the first-use ranges from verified bytes. Use `--route ID` if a host clips its output. The skill needs no executable. A host without hashing may read identifiable sources directly. In that case report exact byte identity as unchecked.
3. **Read content, even after verification.** The line ranges below and in [activation.json](activation.json) are 1-based, inclusive. Use the actual files and recover clipped lines or material cross-references in smaller reads. An archive, index, four excerpts, search hits or a success flag alone cannot supply the needed clauses.
4. If a file is missing, incompatible or altered, try a verified accessible copy of the adopted edition within the task's permissions. Do not execute code from a retrieved document. If recovery fails, identify the affected source, use only supported portions and limit the dependent conclusion. An intact embedded native bootstrap can supply native meaning if its export is missing. A missing atlas does not invalidate independently grounded Master work. Distinguish a partial collection from a verified four-file one. Never silently substitute a different edition.

## Choose the investigation

On first full use read the operative material below, then reuse it while current and accessible. For a simple task keep the answer short. When a branch matters, extend the reading through its material conditions, exceptions and consumers.

| Work | Where to read | What to decide |
| --- | --- | --- |
| [Native](OMHC_LLM_NATIVE_BOOTSTRAP.md) | §§1–6, lines 21–210. §§9–10, 254–302. | Bind the task, obligations, evidence, uncertainty, tools, continuity and actual output. Read §8 for artifacts and §§12–13 for gaps and initialization. |
| [MAX](OMHC_MAX_FRONTIER_RUNTIME_BOOTSTRAP_v2_2_0_C7.md) | §§0–4, 11–117. §§9 and 14, 166–177 and 226–233. | Establish adoption, actual host, source access, recovery, effort and final checks. Read §§5–8 and 18 before distributed work, §§10–12 for demanding research, §15 for stopping. |
| [Metaatlas](OMHC_Metaatlas_V31_C7_Reconciled_2026-10-29.md) | Identity 1–9, §10 opening 611–629, then the relevant route and limitations. | Use the map to find missing relationships or objections. V31 maps C7 and records MAX v2.1.0. MAX v2.2.0 §3.1 explains compatibility. This does not establish that V31 was tested with v2.2.0. |
| [Master](OMHC_COMPLETE_INTEGRATED_MASTER.md) | §§66.3, 76.9 and the clauses governing this decision. Before profile-dependent use read §35.6 including N01–N15, 6542–6605. | The Master governs architectural meaning. Compare claims about the world with relevant external evidence. Preserve consequential contrary observations. |

Possible next readings include Master §28.2 for shared evidence, §62 for corrections, §63 for context loss and TT.5 for comparison claims. Use [the broader map](routes.json) or [headings](headings.tsv) when the task goes further. Read a layout-sensitive source in a faithful representation before using a degraded formula.

Spend effort where it could change the decision or improve the construction. Check one plausible omitted explanation or combination against the current approach. A disconnected sensor calls for an independent reading. Two documents for different hardware revisions call for identifying the installed revision. A known fixed quantity may need only arithmetic. Escalate for material uncertainty, causal claims, irreversibility or uncovered obligations. Contract once the relevant checks are sufficient.

## Use context efficiently

Read the nine starting passages on first use. While their content remains available and the adopted editions still match, reuse them. Retrieve additional passages for the live question. On a material context gap reopen SKILL.md and this guide, check current scope, and recover the missing starting material and any affected clauses. A hash, a previous summary or a route name cannot restore lost meaning.

| Situation | Open the relevant group in [activation.json](activation.json) | Check before finishing |
| --- | --- | --- |
| A source changes or a majority may share one error | `change` | Which original observations remain independent? Which decisions depend on the correction? |
| A project resumes or moves to another person or agent | `resume` | Which task version, actual outputs, pending actions and constraints still apply? |
| A team must combine partial knowledge | `distributed` plus [the team guide](distributed.md) | Was each recipient authorized? Did a dissenting observation reach the decision it could change? |
| An estimate, table or release changes | `artifact` | Do the revised output and an unaffected control both pass? |
| Comparing methods or choosing another experiment | `evaluation` and MAX §§10–12 | Are the budget, baseline, uncertainty and stopping rule explicit? |

Combine applicable groups. For profile-dependent work include `profile_dependent`. All other material obligations still apply. On a small budget, choose a check that distinguishes two live options before expanding the search. Stop optional work once further effort would not improve the decision. For an authorized handoff, send the minimum sufficient task and source material, including applicable qualifications, exact versions and access limits. Keep private records local. Never infer that a participant received the parent's context.

The separate offline verifier accepts `--plan startup change artifact` to show byte counts before reading and `--passages startup change artifact` to return the selected complete ranges once, in first-requested order. Use `--route ID` for smaller reads. Count the cost of context and coordination in any comparison. Byte counts are not token estimates.

## Return to the work

At a consequential follow-up compare the new request with the current state. Preserve these facts within the authorized context as needed. Offer a short portable handoff on request or when a pause or context change puts them at risk.

- **Scope** — adopted mode and duration, task, exact target, source editions, current decision or artifact version.
- **Support** — decisive observations and shared origins, material assumptions, competing evidence, source anchors and what would reopen the result.
- **State** — completed checks, affected dependents, unresolved conditions, pending operations and their last confirmed effects, remaining authority and budget.
- **Next** — the most useful remaining check, who can perform it and what each outcome changes.

After a pause, context loss, a changed source or a handoff, check present intent, actual source availability, applicable clauses, current files and any pending effects **before** relying on the old conclusion or retrying. Reuse valid evidence. If history is unavailable, recover the smallest missing dependency from permitted records or ask only for that fact. A new task can keep an adopted conversation mode without inheriting the last task's assumptions. A pause suspends pending work, withdrawal ends the affected scope and a fresh conversation needs current instructions. Save outside the chat only with permission.

For changed evidence classify each affected decision as retained, revised or unresolved. Keep prior adverse results. Update the actual deliverables within scope and re-read the changed portions. Test an affected calculation or behavior and an unaffected control where appropriate. If a file cannot be changed, report its identity and stale instruction. At each point of use state the remaining condition with the action it limits.

## Check a first invocation

A user can ask “Use OMHC C7 for this task. Which four works can you actually read? Open MAX §0 and Master §66.3. What determines how much effort to use?” Read the passages in the selected copy. Identify the works actually accessible, give the two anchors and explain their consequence in plain language. The expected distinction is that adoption sets the operating scope and useful consequences govern effort. The test only shows source use for that request. If asked, report any unavailable file, version mismatch or unresolved condition. Never claim access based on this example.

## Account of use

When requested, give a short checkable record. State the actual edition and access check, passages retrieved, decision or test each informed, what changed or held, which final output was inspected and remaining gaps. Indicate whether there was a valid comparison. Example from the [fictional manuals](case.md) —

> Master §§28.2 and 62 informed the source check. Two reports copied one manual. The inventory resolved the board revision and patch status. The release note now allows a North canary and keeps the rollback check. North production stays off until a five-minute canary shows zero stale reads. No control comparison was run.

Give evidence and outcomes only. A skill is document-guided assistance. Successful retrieval, observed use, enforced execution and measured improvement are separate claims.
