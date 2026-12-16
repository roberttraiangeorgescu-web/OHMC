# Help with OMHC Field Test

Start with the [offline demo](../README.md#recover-interrupted-ai-agent-tasks). It runs with Node.js 20 or later and uses synthetic data. No account or package installation is required.

| Problem | First check |
| --- | --- |
| A recovery plan says `reconcile` | Compare the attempted operation with its receipt before considering a retry. See [recovery decisions](../docs/tools.md#resume). |
| An MCP client sees no tools | Check the executable, absolute path and transport against the [MCP guide](../docs/tools.md#mcp-integration). |
| A model gives a different answer | Record the baseline, budget and failures using the [evaluation guide](../docs/evaluation.md). |
| An archive or branch differs from the expected files | Pause installation. Compare the [release and checksums](https://github.com/roberttraiangeorgescu-web/OHMC/releases/tag/v0.3.3) with an independently trusted copy. |

For sensitive findings, use [private reporting](../SECURITY.md). For a reproducible problem, follow the [report format](../CONTRIBUTING.md). Use a synthetic example. Keep credentials, private source material, personal information and live task logs out of public issues.
