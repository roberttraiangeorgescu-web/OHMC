# Reporting a result

A particularly useful report shows how one small input changes the correct decision.

- Include the tool or skill name, version and a minimal synthetic input.
- State the observed and expected results. Explain how another reader can check the expected answer.
- For a model comparison include the baseline, context isolation, budget, outcome and failures. Give aggregate measurements only. Label exposed tests as practice.
- Remove credentials, private source text, personal data, payment information and live task logs.

[Local checks](docs/evaluation.md) run without model calls. A test failure or a simpler solution is useful information. No report is required for use.
