# Four reports agree. How many observations support them?

Four reviewers approved a temperature test. A fifth asks when the sensor calibration changed. The project has two units of checking time left. Can the team keep the design work and still trust the release record?

## Try the case offline

1. Read the [task and decision rules](task.json) and [original evidence](evidence.json). Identify where the four reports came from.
2. Apply each [new notice](changed-evidence.json) separately. Classify all twelve conclusions for each notice and choose one next step. Do not execute it.
3. Save a response matching the [answer schema](answer-schema.json). Then open the [scoring guide](evaluation.md) and [answer key](expected-results.json).

For a first attempt, give the reader only the four input files. Keep the scoring files out of the prompt. Any client that can read JSON can try the case. No registration, code execution or reporting is needed.

## Try the full skill

With the [full OMHC C7 skill](https://roberttraiangeorgescu-web.github.io/OHMC/c7/#skill) available, ask the agent to trace each disputed premise to its origin, follow the consequences into the final release decision and preserve independently supported work. Check where its answer changes. Count the cost of reading, checking and rework.

The case is synthetic and its answers are public. Use it for learning and regression checks. It is excluded from unseen research evaluations. This exercise cannot show whether a real team improves with C7.
