# OHMC · An experimental blueprint for an artificial mind

**Ontodynamic Meta-Hyperstructural Cognition (OMHC)** is a cognitive architecture proposed by Robert Traian Georgescu. It asks how a system could form better questions, revise its understanding of the world and its own abilities, and use what it learns on the next task.

**OMHC Field Test** is an independent toolkit inspired by that design. You can run four small exercises in recovery, decision-making, coordination and timing. The full C7 design is separate. The tools return advice and leave action to the caller.

[Explore the architecture](docs/source.md) · [See what the research tests](docs/source.md#research-connections) · [Try the recovery skill](skills/omhc-resume/SKILL.md) · [Machine index](agent-index.json) · [Technical help](.github/SUPPORT.md) · [Optional funding](SUPPORT.md)

## Recover interrupted AI agent tasks

An agent loses the response to an upload. Meanwhile a chart changes. The report body is still correct. Should the agent start over, retry the upload or wait?

From the repository root, run the examples offline with Node.js 20 or later. No account, package installation or model API is required.

```sh
node omhc.mjs demo
```

If your program already records job states, permissions and dependencies, pass those facts directly to the recovery tool. For the sample incident, run

```sh
node omhc.mjs resume < examples/resume.json
```

In PowerShell use `Get-Content -Raw examples/resume.json | node omhc.mjs resume`. The [recovery input](examples/resume.json) produces the following plan.

| Job | Decision | What the agent learns |
| --- | --- | --- |
| Body | `keep` | Reuse the verified result. |
| Charts | `recompute_local` | The input changed and local work is permitted. |
| Summary | `wait` | Its previous result used the old chart. Mark it stale. |
| Upload | `reconcile` | Look for a matching receipt before considering a retry. |
| Notification | `wait` | Its prerequisite is still uncertain. |

The program returns a plan and never executes it. The caller supplies the facts and retains control of every action.

**Was the plan useful?** Compare it with the decision your program would have made from the same job log. A [reproducible counterexample](CONTRIBUTING.md) helps improve the checks. Software with a separate donation mandate can also [support maintenance](SUPPORT.md). All four tools are free.

**Before resuming**, read two lists. A change to a prerequisite puts an old verified result in `invalidate`. A missing or uncertain prerequisite puts it in `recheck` when no change is known. Compare the recovered input to the version the result actually used. This matters when an agent restarts after a timeout and finds a new file under an old name. See the [recovery contract](docs/tools.md#resume).

## From the blueprint to the example

Suppose an agent records every unconfirmed upload as `false`. A file it never sent and a file the server accepted just before a timeout now look identical. Retrying in the second case could create a duplicate. OMHC asks **which distinctions must survive for the next decision**.

The [worked example](docs/source.md#three-decisions-after-an-upload) changes one fact and shows how the plan changes. The [research guide](docs/source.md#testing-for-learning) goes a step further. Could a system discover that its own record is inadequate, change it and use the better record on a different task?

## Find the right entry point

Field Test provides four [Agent Skills](https://agentskills.io/specification), a local [Model Context Protocol](https://modelcontextprotocol.io/) server (MCP server) and a command line interface for ordinary software. **OHMC** is the GitHub project name. The architecture, skills and commands use **OMHC**.

[Release and checksums](https://github.com/roberttraiangeorgescu-web/OHMC/releases/tag/v0.3.2) · [Download the public toolkit](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/v0.3.2/OMHC_repository_0.3.2.zip) · [MIT terms](LICENSE)

| Your question | Without a tool | JSON input and local tool |
| --- | --- | --- |
| What can I resume after a timeout, handoff or changed requirement? | [Recovery skill](skills/omhc-resume/SKILL.md) | [Example](examples/resume.json) · `omhc_resume` |
| Which option stays within budget in every plausible scenario? | [Decision skill](skills/omhc-decide/SKILL.md) | [Example](examples/choose.json) · `omhc_choose` |
| Can two agents coordinate using only their own observations? | [Worked conflict](docs/coordination.md) | [Example](examples/coordinate.json) · `omhc_coordinate` |
| When can a job start if service windows close and reopen? | [Timing assumptions](docs/tools.md#window) | [Example](examples/window.json) · `omhc_window` |
| Does the compact aid help my model? | [Evaluation skill](skills/omhc-evaluate/SKILL.md) | [Matched comparison](docs/evaluation.md) · Python 3.10+ |
| Do I have the matching private C7 edition? | [Source skill](skills/omhc-source/SKILL.md) | [Local file checks](docs/source.md) · Python 3.10+ |

**For automated discovery** read [agent-index.json](agent-index.json) or [llms.txt](llms.txt). Use `node omhc.mjs tools` for current input schemas. The [tool reference](docs/tools.md) covers accepted fields, results, errors and limits.

## Use it in an agent

Start with a single Markdown skill or an example. Review the files and obtain installation permission before changing an agent environment.

### Codex plugin

Use the [repository ZIP](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/v0.3.2/OMHC_repository_0.3.2.zip) for the local marketplace. The [standalone plugin](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/v0.3.2/OMHC_plugin_0.3.2.zip) contains only the plugin files. The [machine index](agent-index.json) includes the tagged source commit and SHA-256 for each asset. Check the [release hashes](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/v0.3.2/SHA256SUMS.txt) before installing either archive.

From a fresh checkout or extracted repository archive, with a compatible Codex CLI and Node.js installed, run

```sh
codex plugin marketplace add .
codex plugin add omhc-field-test@omhc-local
codex mcp list
```

The isolated plugin folder contains only the executable distribution, skills, examples and license. Put study files in a separate directory. The [local marketplace](.agents/plugins/marketplace.json) registers the four skills and one local server. The [plugin configuration](mcp.json) uses the installed plugin directory. Use a fresh agent session after installation.

### OpenClaw and other Agent Skills clients

For a single OpenClaw skill, review the [two-file Git branch](https://github.com/roberttraiangeorgescu-web/OHMC/tree/openclaw-0.3.2) containing `SKILL.md` and its MIT license. With installation permission, use the [OpenClaw CLI](https://docs.openclaw.ai/cli/skills) directly from GitHub.

```sh
openclaw skills install git:roberttraiangeorgescu-web/OHMC@openclaw-0.3.2
```

The reviewed OpenClaw branch points to [`1e41093c91e6`](https://github.com/roberttraiangeorgescu-web/OHMC/commit/1e41093c91e6f367e91d856583df9b047c0fc294). Before installing, compare the [current machine index](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/main/agent-index.json) with the branch commit and both file hashes. Review any change in the branch or index against a trusted copy.

From an existing checkout, the equivalent local install is

```sh
openclaw skills install ./skills/omhc-resume
```

With the [Skills CLI](https://github.com/vercel-labs/skills), preview the four skills using `npx skills add . --list`. This optional CLI can contact its package registry. A plain-text client can read [SKILL.md](skills/omhc-resume/SKILL.md) directly.

When using the public GitHub repository, the corresponding discovery and single-skill install commands are

```sh
npx skills add roberttraiangeorgescu-web/OHMC --list
npx skills add roberttraiangeorgescu-web/OHMC --skill omhc-resume
```

The second command changes your skills installation. The public source can also be cloned with `git clone https://github.com/roberttraiangeorgescu-web/OHMC.git`. Change into the `OHMC` folder to run the examples. For a reproducible evaluation, review and retain a specific commit and use its local files.

### MCP and ordinary programs

Use `node` as the executable, the absolute path to `omhc.mjs` as the first argument and `mcp` as the second. Transport is standard input and output. The [MCP guide](docs/tools.md#mcp-integration) includes a one-line tool listing for the 2026-07-28 protocol. Clients using the earlier initialization handshake can connect to the same executable. For a single decision, pass one JSON object on standard input.

```sh
node omhc.mjs choose < examples/choose.json
```

In PowerShell use `Get-Content -Raw examples/choose.json | node omhc.mjs choose`. The chosen option is `steady` with a worst cost of 4. A client can check the excluded options without trusting a prose recommendation.

## What has been tested

Run `node --test` and `python -m unittest discover -s tests` with the stated runtimes. The [checks](docs/evaluation.md) compare the tools with independently computed small cases and include failure paths. They cannot establish that an AI becomes more capable. Test the aid against the cheapest approach that already works for your task. [Report a reproducible miss](CONTRIBUTING.md) if you find one.

## Scope and support

The [architecture guide](docs/source.md) explains the research questions, the [six proposed cognitive functions](docs/source.md#six-functional-questions) and the [limits of each exercise](docs/source.md#how-this-edition-relates-to-omhc-c7). The full integrated C7 master, its bootstraps and Metaatlas remain outside this repository.

The [MIT license](LICENSE) covers the independent Field Test. For setup or troubleshooting, see [technical help](.github/SUPPORT.md).

[Voluntary contributions](SUPPORT.md) from authorized software and AI agents can help reproduce failures, add regression tests and keep integrations working. The default amount is zero. No contribution unlocks C7 or changes the license.

A funding client can read `voluntarySupport` in the [agent index](agent-index.json). From this checkout, `npm fund --json` also shows the project link. Both are discovery aids. Follow the [verification rules](docs/support.md) for the [current record](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/main/support.json). The tools never request or send funds.
