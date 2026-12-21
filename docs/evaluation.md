# Does the decision aid improve an agent?

The answer is **unmeasured** until an independent comparison shows what changes. There are two different experiments.

For one real project, see [the optional private review](project-review.md). It can preserve a baseline across sessions and describe a trade-off. An observation in that format cannot replace a controlled comparison.

## 1. Check what the software computes

Run these commands from the repository root with Node.js 20+ and Python 3.10+.

```sh
node --test
python -m unittest discover -s tests
```

| Check | Independent comparison or failure condition |
| --- | --- |
| Recovery | 2,048 three-job combinations compared with a repeated reachability calculation. Separate cases cover missing parents, cycles, permissions, external actions and rechecking output after a dependency returns. |
| Information retained | [Three upload histories](evidence.md), all nine flag rules and a direct rule on twelve cases. The direct rule ties the tool on this example. |
| Choice | 768 small cost and budget combinations compared with a threshold search. |
| Timing | 4,096 pairs of schedules checked against integer time simulation, plus boundary and gap examples. |
| Coordination | All 65,536 allowed-output tables for four binary observation pairs compared with a direct search of the 16 possible policies. The test removes each member of each reported conflict. |
| Evaluation | 100 seeded studies with 16 cases each, solved by a second algorithm from the rendered text. The scorer sees altered packets, duplicate answers, invalid encoding, missing files, ties and losses. |

An additional protocol test sends ambiguous inputs and checks that the server correlates each rejection with the correct request. The test also checks that the following message remains usable.

The tests use synthetic data. They are public regression cases. A solver with access to this repository has access to their construction. Full files are unnecessary for these tests.

## 2. Compare three ways of solving the same questions

The [evaluation skill](../skills/omhc-evaluate/SKILL.md) includes the complete instructions. The generator and scorer require Python's standard library. The program itself makes no model calls. Running three fresh model contexts may consume resources in the chosen host.

1. Before looking at any packet, fix the model, settings, time or token cap, permitted tools, stopping rule and handling of failures. Use three independent, clean contexts with the same permissions. Keep other skills, the source collection, the code, answer keys and this guide out of the solving contexts.
2. Run `python skills/omhc-evaluate/scripts/trial.py prepare ../study-01`. Keep the study outside the source and installed plugin directories. Use a new folder. Record the printed plan digest separately with the Python and plugin versions. The plan maps random packet labels to direct work, a short checklist and the compact OMHC method. Keep that plan with the evaluator.
3. Give one context each of `alpha.txt`, `beta.txt` and `gamma.txt`. Save the three original responses unchanged as `alpha.answer`, `beta.answer` and `gamma.answer` inside the study directory. Save an empty response for a failed run. Preserve misses. Do not retry.
4. After the responses are fixed, run `python skills/omhc-evaluate/scripts/trial.py score ../study-01 --plan-sha256 DIGEST --reveal`, replacing DIGEST with the recorded value. Record latency, input and output tokens if available, tool use and total cost separately. Prompt byte counts are only a rough size measure.
5. The score is exact answers out of 16. The four families concern robust choice, local coordination, service windows and recovery. Each comparison reports cases gained, cases lost and the score difference. A dash on a feasible problem is a needless hold. A choice on a problem with no feasible answer is an unsupported commitment. Each study includes a completely uncovered scenario, a feasible all-zero policy and a recovery where permission prevents any restart. Use a capital letter A through E, four binary digits, a canonical nonnegative integer or a sorted set of distinct job letters for the respective families. Use a dash for no feasible answer. Malformed and missing values receive zero and are excluded from attempted decisions. Extra unrecognized lines invalidate a response. The format flag also records partial problems.

Keep the cost of the aid in the comparison. If a smaller method works equally well and costs less, use it for that task. Treat a gain as a reason to repeat the test on new tasks, especially ones where the agent must discover relevant alternatives itself.

Study files are local. A saved plan digest detects edits relative to the copy you retained. It cannot prove who solved a task or exclude outside information. Random labels conceal mapping before assignment, while a solver can still see the guidance it receives.

## A practical transfer test

Take a completed incident, hide the outcome and replace all private details with synthetic IDs. Record the ordinary agent's proposed next move without OMHC. In an independent context, provide the same incident with the [recovery skill](../skills/omhc-resume/SKILL.md). Compare each result with the known outcome. Count duplicate submissions, stale work reused, valid work discarded, unnecessary blocking and total effort. Include examples where doing nothing was correct and examples where progress was possible.

Keep findings about the compact aid separate from any claims about full C7.
