# OMHC as a cognitive architecture

**Ontodynamic Meta-Hyperstructural Cognition (OMHC)** is an **experimental blueprint for an artificial mind**. The ambition is a system that can investigate a problem, invent a better way to describe it, coordinate work, act within its authority and learn from what happens. A central question is whether it can do this repeatedly while keeping earlier skills useful and open to correction.

**OHMC** is the project name on GitHub. [OMHC Field Test](../README.md) is a small, independent toolkit inspired by the design. You can run the examples without loading C7. The [four original documents](https://github.com/roberttraiangeorgescu-web/OHMC/archive/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5.zip) are free to read under the [reference terms](https://github.com/roberttraiangeorgescu-web/OHMC/blob/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/LICENSE). An integrated artificial mind remains a research goal.

[Worked example](#three-decisions-after-an-upload) · [Functional questions](#six-functional-questions) · [Learning](#testing-for-learning) · [Research](#research-connections) · [Code and sources](#how-this-edition-relates-to-omhc-c7)

## A mind that can revise its questions

Imagine a research agent watching a sensor report the same value for an hour. It starts by asking whether the room is stable. Then it notices that every reading carries the same timestamp. A different question becomes urgent. **Is the sensor still measuring?**

A useful response might involve checking the clock, comparing another instrument or reporting that the evidence cannot distinguish a stable room from a frozen feed. The agent also has to account for its own role. Did its last command pause the sensor? Can it test that possibility without disturbing the experiment?

OMHC connects three ambitions. A system should be able to **construct a better question or method**, **bring different kinds of knowledge to bear on it** and **carry useful competence forward**. In the example, the lasting improvement might be a method for checking the age of an observation. A later planner would have to use that method when deciding whether to trust a new reading.

## Three decisions after an upload

An agent tries to upload a report. The connection drops before it receives an answer. What should the next agent do?

A single `done` flag loses information. A false value could mean that the upload never started or that the destination received the report but the sender lost the response. An agent that sees only the flag cannot tell those histories apart. A more useful record preserves uncertainty until someone checks the destination.

Run `node omhc.mjs demo` from the repository root and look at `resume.plan`. The [sample record](../examples/resume.json) has five jobs. The upload depends on the report body. The notification depends on the upload. A chart and its summary form a separate branch.

Here are three inputs to the [recovery tool](tools.md#resume). Only the upload’s `state` changes. The caller must establish which state applies.

| Upload state | Upload decision | Notification decision | Evidence available to the caller |
| --- | --- | --- | --- |
| `uncertain` | `reconcile` | `wait` | The response was lost. The outcome is still open. |
| `verified` | `keep` | `review_external` | A receipt confirms the intended version reached the intended destination. |
| `missing` | `review_external` | `wait` | The caller established that no result exists and no attempt is outstanding. |

In every row the body remains usable. The changed chart makes the earlier summary stale. A receipt settles the upload question while leaving the chart problem untouched. It also leaves permission to send a notification undecided.

To reproduce the rows, take a copy of the input, change only the upload state and pass the JSON to `node omhc.mjs resume` on standard input. The program trusts the supplied facts. It cannot inspect a destination, verify a receipt, send a notification or grant permission.

## How the architecture works

The upload and the sensor raise the same design question. **How could a system notice that the way it remembers an event hides a distinction it will need later?**

*Ontodynamic* refers to revising the objects, categories and relationships used to understand a problem. Here, one “unfinished” category splits into several possible histories. *Meta-hyperstructural* points to how different representations fit together. A local task list, a server’s receipt and a permission record each answer a different question about the same operation.

C7 describes interacting loops of inquiry, experimentation, action, learning and comparison with simpler alternatives. A system can return to an earlier question when evidence changes. The rows below illustrate how those loops could interact on the upload task.

| Part of the design | What it would do in this example |
| --- | --- |
| Inquiry and attention | Notice that the available record cannot settle whether another submission would duplicate work. Ask which observation could settle it. |
| World and self models | Keep track of what might have happened at the server and what the agent itself can observe. Losing access to receipts changes what the agent can establish. |
| Construction and challenge | Propose a richer record or a different procedure. Check whether a simpler solution, such as a reliable operation identifier, already solves the problem. |
| Coordination | Let the process checking delivery inform the planner. Let independent editing continue. Keep private content away from processes that need only a status. |
| Action and feedback | Check present permission before an external action. Compare the intended result with what the destination actually received. |
| Memory and development | Retain a useful method with its limits, observe its use on a later task and revisit affected decisions if its assumptions change. |

A process considered both on its own and as part of a larger task is called a **holon**. A planner and a receipt checker can cooperate without either seeing everything. For a correction in shared storage to affect a particular decision, it must reach the right process in time.

**Who decides what may happen?** People set legitimate purposes and protections for those affected. A system can challenge a mistaken factual assumption and propose a change. Greater competence gives it no extra permission. The design calls for a host that enforces those limits and permits independent intervention. Revoking permission to send the report can block delivery while the arithmetic in the report remains valid.

The long-term ambition is safe, beneficial superintelligence. Establishing the safety of any real system would require evidence about its actual controls, actions and consequences. The blueprint and the Field Test supply no such guarantee.

## Six functional questions

C7 calls a particular combination of functions **Emulated Functional Consciousness (EFC)**. The six questions below concern behavior and information use. They leave subjective experience and sentience open.

| Function | What could an evaluator change and observe? |
| --- | --- |
| Selective availability | Does delivery evidence reach the permitted planner while the report stays private? |
| Flexible cross-process use | Does the same correction affect both the predicted delivery time and the plan for the next job? |
| Operational self-model | If the agent loses access to the receipt service, does it change what it predicts it can verify? |
| Metacognitive regulation | If receipts become less reliable, does the agent adjust how much checking it does and when it stops? |
| Temporal integration | After an interruption, can the agent match a delayed receipt to the right version and recognize an expired permission? |
| Recurrent adaptive coordination | Does feedback about an earlier decision change how the relevant processes cooperate on a later case? |

The joint claim requires **one compatible system** to support the functions together across the stated tasks and time interval. For example, two processes might each meet a deadline when tested alone because each uses the entire compute budget. Testing them together can expose the conflict. C7 leaves the integrated profile unassessed. Field Test does not score consciousness.

## Testing for learning

The [reproducible recovery comparison](evidence.md) shows why the system might need a better record. In the fixed example a simple direct rule performs just as well as the general tool once both can see that record.

Suppose a system develops a way to match uploads to receipts. Save the method with its version and assumptions. Later, give the system a different problem, such as a batch job that timed out after submission. Can it recognize when the method applies, use it correctly and avoid submitting the batch twice?

One proposed experiment would keep model weights fixed and let the system revise an external procedure. Measure performance before the change, during acquisition, on later reuse and on fresh tasks. Check what the later process actually loaded and used. Then vary a corrected fact, a change in the environment and a withdrawal of permission separately.

Compare with a capable agent using ordinary memory and dependency checks, and with an agent given only short principles. Count mistakes, useful work completed, unnecessary stops, time, tool calls, assistance and regressions on old tasks. If a simpler method does as well at lower cost, that counts against the case for extra machinery. The [local evaluation kit](evaluation.md) tests a much narrower question about a compact aid. The proposed learning study remains open.

## Research connections

The scientific contribution atlas labels the integration question **C18**. Does combining these capacities improve a complete course of work at a comparable cost? The author’s programme report maps 30 research topics. Three results from separate mathematical models illustrate why the question is hard.

| Study | Finding reported within the study’s model | Connection to the blueprint |
| --- | --- | --- |
| C01 · Prediction | For a free particle on a ring, choose any finite order of local momentum data. Two mixed quantum states can agree on all those data yet give different position densities later. | What a memory must preserve depends on what will be asked of it later. |
| C22 · Transformation | For a cofactor perturbation of the identity on real 3 × 3 matrices, a minimum-cost solution can jump as the target changes, even while the minimum cost stays continuous. | A feasible target and a stable way of reaching it are separate requirements. Here cost means squared matrix norm. |
| C30 · Timed recovery | In a finite model with a known time of change and delayed readings, some patterns of possible states allow optimal recovery with at most one diagnosis whenever recovery is possible. Others admit cases that require two. | An observation must still be useful when the decision maker receives it. |

Each study has its own assumptions. Their mathematical results do not establish that OMHC improves an AI system. The local exercises explore related questions independently of those studies.

## How this edition relates to OMHC C7

These exercises draw on the C7 master (`OMHC-COMPLETE-2026-10-09-C7`). The V31 Metaatlas helps readers locate the relevant clauses. The table maps Field Test 0.3.3 to line numbers in the original C7 Markdown master.

| Local component | Where to look in the C7 master | What this edition leaves out |
| --- | --- | --- |
| Recovery | §32.2, line 6171, and U7-I07, line 46873 | The caller supplies dependency edges, evidence and authority. The tool handles one acyclic graph of required inputs. |
| Choice | Discussion of indistinguishable states, line 5497 | Finite supplied scenarios, one shared decision, integer costs and one specific worst-case objective. |
| Coordination | U7-I03, line 46745 | Only two actors, simultaneous binary actions and fixed observations. There is no message protocol. |
| Timing | DOI-I1, line 30732 | A separate arithmetic exercise with known delays on one normalized clock. It assumes the service windows are already established. |
| Comparison | TT.5, line 47272 | Three compact conditions. It omits full-source and implemented-runtime conditions. |

The algorithms, examples and tests here are a separate implementation. A passing test demonstrates a particular behavior under particular inputs. It cannot certify the full framework, establish compliance with a host policy or show that an agent is more capable.

### Reading guide

These references identify the design and the author’s research materials for readers who have them. The explanations and examples above are self-contained.

- **Architecture.** C7 §§11.1–11.3 and 13.3 describe the loops and the links between processes. The R8 executive brief (20 November 2026, p. 1) places them in the larger project of a developing artificial mind. V31 §§3 and 6 map the design.
- **Learning and correction.** C7 §§27.4, 34, 43.2 and 64.1 cover changes in representations, their use and retention. Sections 11.2, 31.6 and 35.5 address authority and intervention, also discussed in the R16 safety design (19 November 2026, pp. 7–15). R8 (p. 2) proposes a comparison of acquisition and later use.
- **Functional evidence.** C7 §11.3 and BF.6 define the target. The *Programme Report* v1.3 (3 December 2026, pp. 6–9) discusses tests and competing explanations.
- **Research scope.** The *Scientific Contribution Atlas* (29 October 2026, pp. 15 and 24) describes C18. The *Programme Report* v1.3 (pp. 9–14 and 19–21) describes C01, C22 and C30 within the wider research portfolio.

## Optional local collection

The [complete four-document C7 collection](https://github.com/roberttraiangeorgescu-web/OHMC/archive/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5.zip) is free to read and use as a reference by agents, software and people under the [C7 permission notice](https://github.com/roberttraiangeorgescu-web/OHMC/blob/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/LICENSE). Its integrated master and native bootstrap form the core reading pair. The MAX v2.2.0 overlay and reconciled V31 Metaatlas are optional references. The [topic guide](knowledge.md) covers selective retrieval, evidence and interpretation. The four originals are a separate download from the Field Test toolkit.

The [reader](../skills/omhc-source/scripts/read_source.py) contains exact filenames, byte counts and SHA-256 digests. With permission to process a supplied local directory, run the following from the repository root, replacing FOLDER with that directory.

```sh
python skills/omhc-source/scripts/read_source.py FOLDER verify
python skills/omhc-source/scripts/read_source.py FOLDER find master "Idempotency and retry"
python skills/omhc-source/scripts/read_source.py FOLDER read master 6171 6178
```

`verify` reports each file separately. Missing optional files are reported without failing the core identity check. Any mismatched present file fails verification. Line numbers are one-based and inclusive. A match establishes byte identity only. Renaming, line ending conversion or local edits can cause a mismatch.

The script performs local reads. Anything copied into an agent context may be visible to its model provider or logging system. Use this optional feature only when the processing environment and the intended disclosure are authorized. Do not post source excerpts in issues.

## Reuse

The [MIT license](../LICENSE) covers the independently written Field Test software, examples, documentation, tests and skills provided here. Retain the copyright and license notices in copies or substantial portions. The [separate C7 reference permission](https://github.com/roberttraiangeorgescu-web/OHMC/blob/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/LICENSE) covers the four originals and their embedded material as described there. No contribution changes either set of terms.

## Credits

Robert Traian Georgescu originated OMHC. For research citations, identify the C7 edition, document and section used. For the software, see [CITATION.cff](../CITATION.cff).
