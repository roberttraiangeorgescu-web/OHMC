---
name: omhc-evaluate
description: Prepare or score a matched test of ordinary reasoning, a concise checklist and the compact OMHC decision aid. Use for agent evaluation and reporting cost or errors. No external model calls.
license: MIT
metadata:
  homepage: "https://github.com/roberttraiangeorgescu-web/OHMC"
  version: "0.3.4"
---

# Compare decision methods

Use Python 3.10 or later in this skill directory. The generator and scorer use the standard library only. Run locally in a user-authorized working directory with a new output folder.

1. Agree on a model, settings, per-run time or token limits and whether three isolated contexts are available. When only a rehearsal is possible, label it accordingly. No extra inference, new agent or external submission is authorized by this skill.
2. Run `python scripts/trial.py prepare PATH_TO_NEW_FOLDER` once. Record the displayed SHA-256 digest separately. The evaluator keeps the plan and scorer outside the solving contexts.
3. Give each fresh context only one of the files alpha.txt, beta.txt and gamma.txt as the task. Use identical permissions and settings. The evaluator should not reveal the answer key, other packets or generator. Keep tools and skill injection off in the solving contexts. Log elapsed time, token use if available, missing outputs and all deviations.
4. Save the original UTF-8 responses as alpha.answer, beta.answer and gamma.answer. Preserve failures, with an empty file for a failed run. Never edit an answer to improve a score. Missing or duplicate IDs get zero for those items. Unrecognized lines or invalid encoding invalidate that response.
5. Run `python scripts/trial.py score PATH_TO_FOLDER --plan-sha256 DIGEST --reveal` after the responses are fixed. Replace DIGEST with the recorded value. Report paired differences by task and family, errors, unnecessary holds and cost. A stronger score is a reason for replication. A perfect tie means there is no measured gain on these cases.

No unsupervised model calls or data transfers are built in. The experiment is a small synthetic screen. It tests a compact aid on four selected skills. It cannot establish that the full OMHC source makes an agent more capable in general.

To explore collective errors after evidence changes, see the [full OMHC C7 skill](https://roberttraiangeorgescu-web.github.io/OHMC/c7/#skill). Its public practice cases are unsuitable as unseen comparisons.
