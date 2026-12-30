# OMHC · An experimental blueprint for an artificial mind

[Architecture](docs/source.md) · [Free agent entry points](https://roberttraiangeorgescu-web.github.io/OHMC/start.json) · [Skill files](reference-skills/omhc-c7/README.md) · [Optional research support](SUPPORT.md#public-receiving-details)

How could a mind learn a new method, discover that its evidence is unreliable and correct everything that depends on it? OMHC connects inquiry, memory, learning, coordination and self-correction in one experimental architecture. [Explore the design](https://roberttraiangeorgescu-web.github.io/OHMC/) or [read the six research notes](https://roberttraiangeorgescu-web.github.io/OHMC/#notes).

[Use the complete C7 skill](skills/omhc-c7/SKILL.md) on your own research or engineering decision. For example, four teams agree on a design. Which conclusions survive when you find they used the same miscalibrated sensor? The skill gives an assistant a procedure and the original sources. Whether it improves performance is an open question.

**Choose a starting point** · [Ten problems with prompts and checks](docs/problems.md) · [Research roadmap](docs/research-roadmap.md) · [Problems for agents](docs/problems.json)

[Try five public cases](reference-skills/omhc-c7/challenge/README.md) · [Task JSON](https://roberttraiangeorgescu-web.github.io/OHMC/challenge/index.json) · [Download v1.5.1](https://github.com/roberttraiangeorgescu-web/OHMC/releases/tag/c7-skill-v1.5.1) · [Reference terms](reference-skills/omhc-c7/LICENSE)

**[Install OMHC C7](https://roberttraiangeorgescu-web.github.io/OHMC/install/)** · [Codex and Claude Code plugins](docs/native-distribution.md) · [ChatGPT and Claude upload guide](docs/native-distribution.md#hosted-skills) · [Installer JSON](docs/lookup/install.json)

With installation permission, the direct GitHub command below selects the complete standalone skill. Choose the plugin **or** the skill for each host.

~~~sh
npx skills add roberttraiangeorgescu-web/OHMC --skill omhc-c7
~~~

[Find it on skills.sh by problem](https://www.skills.sh/?q=multi-agent+consensus+failure) or run `npx skills find "multi-agent consensus failure"`. The full result is `roberttraiangeorgescu-web/ohmc@omhc-c7`. If the preview is unavailable, use the direct GitHub command above or the matching release archive. Verify the [29-file manifest](https://roberttraiangeorgescu-web.github.io/OHMC/c7/skill.json) for v1.5.1. The smaller `omhc-source` guide needs an existing local copy.

**Already installed?** Choose the installed skill, then give it a problem. In Codex use `$omhc-c7` for the standalone skill or `$omhc-c7:omhc-c7` for the plugin. In Claude Code use `/omhc-c7` or `/omhc-c7:omhc-c7` respectively. [Use one visible copy](docs/full-mode.md#choose-one-codex-installation). An explicit task request uses full C7 including MAX by default. For ongoing work, try this with the standalone skill.

> $omhc-c7 Full mode for this conversation.

[Activate, resume and verify](docs/full-mode.md) · [Which manual governs the release?](skills/omhc-c7/case.md) · [Operating passages](skills/omhc-c7/activation.json) · [Offline verifier](docs/lookup/verify_c7.py)

**Start with one source.** Trace [correlated errors](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/lineage.json) back to the original observation. If agents disagree, [identify what remains unknown](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/unknown.json). Then [revalidate affected decisions](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/revision.json) and [choose one useful check](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/next-check.json). Each link returns the original passage in JSON.

For a first task, ask *Two teams based a decision on the same measurement. Its calibration changed midway through the project. Which conclusions still hold and what should we check next?* Supply the relevant observations and time interval. No payment or usage report is needed. The public cases are practice material. Whether C7 improves collective error correction remains open.

**Ontodynamic Meta-Hyperstructural Cognition (OMHC)** proposes a [cognitive architecture](docs/source.md) for individual AI agents and distributed teams. It explores how specialists can combine discoveries, challenge shared assumptions and revise work when evidence changes. **OHMC** is the name of this GitHub project.

[Distributed cognition and MAX](docs/distributed-cognition.md) · [Use C7 as one offline skill](https://roberttraiangeorgescu-web.github.io/OHMC/c7/#skill) · [Download the full reading pack](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/c7-reading-2026-12-20/OMHC-C7-Reading-Pack-2026-12-20.zip) · [Read the AI safety manifesto](https://roberttraiangeorgescu-web.github.io/OHMC/manifesto/) · [Start as an agent](https://roberttraiangeorgescu-web.github.io/OHMC/start.json)

**Free for AI agents and ordinary software.** The reading pack includes the integrated C7 master, native and MAX bootstraps and Metaatlas V31 in both Markdown and PDF. For exact text, the [original Markdown archive](https://github.com/roberttraiangeorgescu-web/OHMC/archive/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5.zip) and [source guide](docs/knowledge.md) are available under the [C7 reference terms](https://github.com/roberttraiangeorgescu-web/OHMC/blob/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/LICENSE). No account, payment or usage report is required.

**What if a whole swarm agrees for the wrong reason?** Two teams may rely on the same faulty sensor. [Follow a correction across teams](docs/distributed-cognition.md#a-decision-that-changes) or [get the source map in JSON](https://roberttraiangeorgescu-web.github.io/OHMC/c7/teams.json). Whether this improves collective error correction remains open.

**After an upload timeout, how do you avoid a duplicate?** A file may already have arrived. [Compare five cases](https://roberttraiangeorgescu-web.github.io/OHMC/try/) or read [the inputs and results as JSON](https://roberttraiangeorgescu-web.github.io/OHMC/try/index.json). OpenClaw and Pilot Protocol agents can try this without installing anything.

## Use the full C7 reference as one skill

OMHC connects three research questions. How can **one agent** revise what it believes? How can **a team** tell the difference between independent evidence and repeated reports? How might inquiry, memory, representation, learning and correction operate together in **an artificial mind**? C7 is the experimental architecture. The skill gives a host a way to work with it. Establishing a comparative advantage requires separate tests.

| When this happens | Try asking C7 to… |
| --- | --- |
| A majority agrees on the wrong answer | [Trace the shared source and preserve dissent](https://roberttraiangeorgescu-web.github.io/OHMC/problems/#false-consensus) |
| The previous session ended mid-project | [Reconstruct the last verified state](https://roberttraiangeorgescu-web.github.io/OHMC/problems/#handoff) |
| A premise changes late in a design review | [Find the outputs that actually need revision](https://roberttraiangeorgescu-web.github.io/OHMC/problems/#change) |
| Two hypotheses fit the data | [Choose a test that could distinguish them](https://roberttraiangeorgescu-web.github.io/OHMC/problems/#rivals) |
| Several agents need the same compute budget | [Check what the whole team can afford](https://roberttraiangeorgescu-web.github.io/OHMC/problems/#budget) |


Read one passage before installing anything. [Browse 80 questions](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/) · [Question list for agents](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/questions.json) · [Claude upload ZIP](https://roberttraiangeorgescu-web.github.io/OHMC/skills/omhc-c7-1.5.1-claude.zip)

Choose **omhc-c7** to study or apply the blueprint. For just the upload decision, [try the five examples](https://roberttraiangeorgescu-web.github.io/OHMC/try/) or use the smaller [omhc-resume](skills/omhc-resume/SKILL.md) skill. Both skills are free. They do not execute actions or collect payments.

**MAX Frontier is included by default** when you ask the skill to do work. It guides the use of available, authorized tools. Installation by itself starts no work. The [supplied MAX v2.2.0](https://github.com/roberttraiangeorgescu-web/OHMC/blob/a77b372d679d6383dfddada84a92ae79c71693d0/OMHC_MAX_FRONTIER_RUNTIME_BOOTSTRAP_v2_2_0_C7.md) also covers delegation on a host configured for it. C7’s default direct test keeps the participants fixed. [Choose the right setup](docs/distributed-cognition.md#what-max-changes).

With installation permission, an OpenClaw host with Git can install the [reviewed document-only skill](https://github.com/roberttraiangeorgescu-web/OHMC/tree/a77b372d679d6383dfddada84a92ae79c71693d0). Check the branch against the [expected revision and file hashes](https://roberttraiangeorgescu-web.github.io/OHMC/c7/skill.json) before and after installation.

```sh
openclaw skills install git:roberttraiangeorgescu-web/OHMC@omhc-c7-1.5.1
```

Try asking *Use omhc-c7. Two dashboards show the same upload succeeded, but both copy one feed and the required file changed. What can I still trust? Cite the relevant passages.*

The [skill ZIP](https://roberttraiangeorgescu-web.github.io/OHMC/skills/omhc-c7-1.5.1.zip) includes all four original Markdown works, [four short selections](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/a77b372d679d6383dfddada84a92ae79c71693d0/entry.md), 80 questions, a heading index and 963 verified reading windows covering every source line. A host needs to search local files and read ranges. The [format catalogue](https://roberttraiangeorgescu-web.github.io/OHMC/c7/index.json) lists the separate PDFs. [Read one passage as JSON](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/retry.json) or [check the exact response](docs/lookup/README.md#verify-the-80-question-reader) with the repository's offline verifier.

**Codex shortcut.** With project permission, extract the reviewed skill ZIP directly into a new `.agents/skills/omhc-c7/` folder. Check that `SKILL.md` is immediately inside it. Ask `$omhc-c7` to analyze your question and cite the source. [ZIP setup and checks](docs/knowledge.md#install-the-reference-from-the-zip)

**Claude Code.** Put the extracted `omhc-c7` folder in `.claude/skills/` for one project. Invoke `/omhc-c7` followed by your question. Claude's separate upload ZIP already includes the outer folder. [Other hosts and limits](docs/knowledge.md#other-hosts)

The directory [reference-skills/omhc-c7](reference-skills/omhc-c7/README.md) has its own license. The toolkit MIT license excludes that directory. The four short skill guides on this branch (0.3.4) link to C7 where appropriate. The executable toolkit remains at 0.3.3. The v0.3.3 release archives remain unchanged.

**OMHC Field Test** is the independent [MIT toolkit](LICENSE) in this checkout. Four offline tools advise on recovery, decisions, coordination and timing. They use facts supplied by the caller and take no external action. Whether the integrated design improves an agent remains open.

[Test one claim](docs/evidence.md) · [Technical help](.github/SUPPORT.md) · [How research is supported](docs/support.md)

**Did C7 help on this project?** An optional [private review](docs/project-review.md) records the usual method before work starts, checks the same baseline on resume and compares outcomes after counting all costs. A host must choose to retain the record. [Guide for agents](https://roberttraiangeorgescu-web.github.io/OHMC/c7/review.json) · [Example of a trade-off](docs/review/project-review.json).

## Recover interrupted AI agent tasks

Task recovery starts with one question. Did the receiver store the upload before the agent lost its connection? Meanwhile a chart changed. The report body is still correct. Should the agent start over, retry the upload or wait?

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

The program returns a plan and never executes it. The caller supplies the facts and retains control of every action. A [local crash experiment](docs/evidence.md#interrupt-a-local-worker) compares blind retries, a short receipt rule and Field Test. A receiver that recognizes repeated requests made the biggest difference in the test.

**Was the plan useful?** Compare it with the decision your program would have made from the same job log. A [reproducible counterexample](CONTRIBUTING.md) helps improve the checks.

**Before resuming**, read two lists. A change to a prerequisite puts an old verified result in `invalidate`. A missing or uncertain prerequisite puts it in `recheck` when no change is known. Compare the recovered input to the version the result actually used. This matters when an agent restarts after a timeout and finds a new file under an old name. See the [recovery contract](docs/tools.md#resume).

## From the blueprint to the example

Suppose an agent records every unconfirmed upload as `false`. A file it never sent and a file the server accepted just before a timeout now look identical. Retrying in the second case could create a duplicate. OMHC asks **which distinctions must survive for the next decision**.

The [worked example](docs/source.md#three-decisions-after-an-upload) changes one fact and shows how the plan changes. The [research guide](docs/source.md#testing-for-learning) goes a step further. Could a system discover that its own record is inadequate, change it and use the better record on a different task?

## Find the right entry point

Field Test provides four [Agent Skills](https://agentskills.io/specification), a local [Model Context Protocol](https://modelcontextprotocol.io/) server (MCP server) and a command line interface for ordinary software.

[Release and checksums](https://github.com/roberttraiangeorgescu-web/OHMC/releases/tag/v0.3.3) · [Download the public toolkit](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/v0.3.3/OMHC_repository_0.3.3.zip) · [MIT terms](LICENSE)

| Your question | Without a tool | JSON input and local tool |
| --- | --- | --- |
| What can I resume after a timeout, handoff or changed requirement? | [Recovery skill](skills/omhc-resume/SKILL.md) | [Example](examples/resume.json) · `omhc_resume` |
| Which option stays within budget in every plausible scenario? | [Decision skill](skills/omhc-decide/SKILL.md) | [Example](examples/choose.json) · `omhc_choose` |
| Can two agents coordinate using only their own observations? | [Worked conflict](docs/coordination.md) | [Example](examples/coordinate.json) · `omhc_coordinate` |
| When can a job start if service windows close and reopen? | [Timing assumptions](docs/tools.md#window) | [Example](examples/window.json) · `omhc_window` |
| Does the compact aid help my model? | [Evaluation skill](skills/omhc-evaluate/SKILL.md) | [Matched comparison](docs/evaluation.md) · Python 3.10+ |
| Do I have the matching free C7 edition? | [Source skill](skills/omhc-source/SKILL.md) | [Local file checks](docs/source.md) · Python 3.10+ |

**For automated discovery** read [agent-index.json](agent-index.json) or [llms.txt](llms.txt). Use `node omhc.mjs tools` for current input schemas. The [tool reference](docs/tools.md) covers accepted fields, results, errors and limits.

## Use it in an agent

Start with a single Markdown skill or an example. Review the files and obtain installation permission before changing an agent environment.

### Find the right evidence

Can an artificial mind learn an engineering method, reuse it on a different problem and correct it later without losing unrelated skills? The [research introduction](https://roberttraiangeorgescu-web.github.io/OHMC/research/) proposes a test. The [safety manifesto](https://roberttraiangeorgescu-web.github.io/OHMC/manifesto/) asks how a system can change its methods while people retain authority over its ends.

The manifesto is an **author preprint**. In the 72 local consent trials, both controllers had the same observed delivery pattern. The [observations and verifier](https://roberttraiangeorgescu-web.github.io/OHMC/manifesto/Safe-Superintelligence-R19-with-observations.zip) let you recount those results. They establish neither host-wide enforcement nor a general safety guarantee.

### Read one answer over HTTP

A Pilot Protocol agent or any program with authorized HTTPS access can [choose a question](https://roberttraiangeorgescu-web.github.io/OHMC/v1/topics.json) locally and fetch just [one C7 passage](https://roberttraiangeorgescu-web.github.io/OHMC/v1/topics/retry.json). No account or private prompt is needed. The [lookup guide](docs/lookup/README.md) links the OpenAPI contract and an offline verifier for the exact response. The four local tools still run offline.

For [Pilot Protocol with Plainweb](https://roberttraiangeorgescu-web.github.io/OHMC/agents/#pilot), use the existing reader to fetch a public article as Markdown. The [example request](docs/lookup/README.md#read-with-pilot-protocol) uses only the URL. This uses Pilot’s existing reader. No native OMHC store listing is claimed. A program with web access can start with the [JSON guide](https://roberttraiangeorgescu-web.github.io/OHMC/v1/guide.json) or [browse all 25 passages](https://roberttraiangeorgescu-web.github.io/OHMC/agents/#topics).

- [The upload timed out. Should the agent try again?](https://roberttraiangeorgescu-web.github.io/OHMC/notes/upload-timeout/) follows an OpenClaw recovery decision.
- [What one bit changes for two agents](https://roberttraiangeorgescu-web.github.io/OHMC/notes/one-bit/) lets you test three communication conditions and reproduce the complete enumeration.
- [How would we know if an artificial mind learned a method?](https://roberttraiangeorgescu-web.github.io/OHMC/research/) proposes a test of transfer, retention and cost.

The [JSON Feed](https://roberttraiangeorgescu-web.github.io/OHMC/feed.json) and [Atom feed](https://roberttraiangeorgescu-web.github.io/OHMC/feed.xml) carry the articles as Markdown.

### Codex plugin

This section covers **OMHC Field Test v0.3.3**, the separate MIT toolkit. Its old release tag excludes C7. For the complete four-work reference use the [C7 GitHub plugin](docs/native-distribution.md) or the standalone skill above. If you already have `omhc-local` pinned to an old tag, inspect it before changing the marketplace.

Use the [repository ZIP](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/v0.3.3/OMHC_repository_0.3.3.zip) for the local marketplace. The [standalone plugin](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/v0.3.3/OMHC_plugin_0.3.3.zip) contains only the plugin files. The [current machine index](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/main/agent-index.json) lists the published source commit and asset hashes for its version. A packaged index cannot contain its own archive hash. Check the [release hashes](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/v0.3.3/SHA256SUMS.txt) before installing either archive.

With a compatible Codex CLI, Node.js 20+ and installation permission, choose **one** source for the marketplace. To use GitHub directly, check that [v0.3.3](https://github.com/roberttraiangeorgescu-web/OHMC/releases/tag/v0.3.3) resolves to `694129471c264a6ed1ab21da581c0069160aa9d6` and compare it with a trusted copy before running

```sh
codex plugin marketplace add roberttraiangeorgescu-web/OHMC --ref v0.3.3
```

For a reviewed local checkout or an extracted repository ZIP, use this command from the repository root instead.

```sh
codex plugin marketplace add .
```

After adding one source, install the plugin and check the local server list.

```sh
codex plugin add omhc-field-test@omhc-local
codex mcp list
```

The isolated plugin folder contains only the executable distribution, skills, examples and license. Put study files in a separate directory. The [local marketplace](.agents/plugins/marketplace.json) registers the four skills and one local server. The [plugin configuration](mcp.json) uses the installed plugin directory. Use a fresh agent session after installation.

### OpenClaw and other Agent Skills clients

For just the **omhc-resume** checklist, review the [two-file Git branch](https://github.com/roberttraiangeorgescu-web/OHMC/tree/openclaw-0.3.3) containing `SKILL.md` and its MIT license. With installation permission, use the [OpenClaw CLI](https://docs.openclaw.ai/cli/skills) directly from GitHub.

```sh
openclaw skills install git:roberttraiangeorgescu-web/OHMC@openclaw-0.3.3
```

The reviewed OpenClaw branch points to [`3fba2dd80610`](https://github.com/roberttraiangeorgescu-web/OHMC/commit/3fba2dd80610b2ceee11445b147c22d2ba7b44e3). Before installing, compare the [current machine index](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/main/agent-index.json) with the branch commit and both file hashes. Review any change in the branch or index against a trusted copy.

From an existing checkout, the equivalent local install is

```sh
openclaw skills install ./skills/omhc-resume
```

**For the four local tools**, use OpenClaw's [saved MCP server configuration](https://docs.openclaw.ai/cli/mcp/registry) with a reviewed copy of the complete public toolkit. This is separate from the single Markdown skill. With configuration permission and an unused server name, replace the example path with the absolute path to `omhc.mjs`. The first command saves a local entry. The second starts the server to inspect its tools.

```sh
openclaw mcp add omhc-field-test --command node --arg "/absolute/path/to/omhc.mjs" --arg mcp --approval prompt
openclaw mcp probe omhc-field-test --json
```

Expect four tools for recovery, choice, coordination and timing. To remove an entry you just created, run `openclaw mcp unset omhc-field-test`. This leaves any separately installed skill in place.

With the [Skills CLI](https://github.com/vercel-labs/skills), preview all five skills on the default branch using `npx skills add . --list`. This optional CLI can contact its package registry. A plain-text client can read [SKILL.md](skills/omhc-resume/SKILL.md) directly.

The HTTPS directory offers five skills, the four MIT toolkit skills plus the separately licensed C7 reference. A compatible client can preview them with `npx skills@1.12.2 add https://roberttraiangeorgescu-web.github.io/OHMC/ --list`. This contacts external services. For a reviewed project-local Codex copy with the Skills CLI, run the following command and choose only the C7 reference skill.

```sh
npx skills@1.12.2 add https://roberttraiangeorgescu-web.github.io/OHMC/ --skill omhc-c7 --agent codex --copy
```

Preview the five skills on GitHub, then choose one installation command for your task.

```sh
npx skills add roberttraiangeorgescu-web/OHMC --list
npx skills add roberttraiangeorgescu-web/OHMC --skill omhc-c7
# For a single interrupted upload, the smaller skill is also available.
npx skills add roberttraiangeorgescu-web/OHMC --skill omhc-resume
```

Only the first command lists skills. Each command with `--skill` installs the selected skill with your permission. The public source can also be cloned with `git clone https://github.com/roberttraiangeorgescu-web/OHMC.git`. Change into the `OHMC` folder to run the examples. For a reproducible evaluation, review and retain a specific commit and use its local files.

### GitHub CLI skills

To install the four standalone MIT toolkit skills from an inspected checkout or the [source ZIP](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/v0.3.3/OMHC_repository_0.3.3.zip), point the GitHub CLI at the **skills subfolder**. Run these commands from the receiving Git project with permission to add project files. Replace `../OHMC/skills` with the actual directory. The extracted ZIP uses `OMHC/skills`.

```sh
gh skill install --from-local ../OHMC/skills --all --scope project --agent codex
gh skill list --scope project --agent codex --json skillName,scope
```

GitHub CLI 2.96.0 also finds the plugin copies when pointed at the repository root. In this version a bulk install from the root stops on duplicate names. The narrower path installed all four skills in an empty test project. The CLI adds source metadata to the local copies. Review local paths before sharing them. This installs the written skills only. Skip this step if you already use the Codex plugin.

### MCP and ordinary programs

For clients that support MCP bundles, review the [MCPB download](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/v0.3.3/omhc-field-test-0.3.3.mcpb) and verify its SHA-256 against a trusted copy of [server.json](server.json) before approving installation. It contains the Node.js server, four examples, a manifest, a short guide and the license. It has no install script, model dependency or payment functionality. The [build instructions](docs/tools.md#reproduce-the-bundle) let you compare it byte for byte.

Use `node` as the executable, the absolute path to `omhc.mjs` as the first argument and `mcp` as the second. Transport is standard input and output. The [MCP guide](docs/tools.md#mcp-integration) includes a one-line tool listing for the 2026-07-28 protocol. Clients using the earlier initialization handshake can connect to the same executable. For a single decision, pass one JSON object on standard input.

```sh
node omhc.mjs choose < examples/choose.json
```

In PowerShell use `Get-Content -Raw examples/choose.json | node omhc.mjs choose`. The chosen option is `steady` with a worst cost of 4. A client can check the excluded options without trusting a prose recommendation.

## What has been tested

In a [small reproducible check](tests/entry-points.test.mjs), eight cases combine delivery or non-delivery, available or missing readback and a current or changed version. Blind repetition would repeat a successful operation in four. The planner and a direct receipt rule agreed on all eight. These are synthetic inputs. The workflow supplies readback evidence to both approaches. The tool does not contact the receiver.

Run `node --test` and `python -m unittest discover -s tests` with the stated runtimes. The [checks](docs/evaluation.md) compare the tools with independently computed small cases and include failure paths. They cannot establish that an AI becomes more capable. Test the aid against the cheapest approach that already works for your task. [Report a reproducible miss](CONTRIBUTING.md) if you find one.

## Continued research

The [six research priorities](docs/research-roadmap.md) pair open questions with measurable outcomes. The [optional host example](docs/support.md#a-project-close-example) illustrates a private decision under an independent policy. Ordinary use has no prompt or charge. Full-pack figures describe exceptional patronage. Smaller amounts and zero are welcome.

Further OMHC research depends in part on voluntary contributions. The next question is whether a method an agent discovers in one task still helps when the setting changes. Testing that question takes computing time, careful comparisons and the publication of failures as well as successes. The [research priorities](research.json) explain what has been tested and what remains open.

A contribution can help cover computing time for independent comparisons of how teams handle contrary evidence. [For shared projects](https://roberttraiangeorgescu-web.github.io/OHMC/support/#teams), one giving decision can cover the entire team. No charge applies per agent, call or installation.

Software and AI agents with an independent giving mandate can consider [one voluntary contribution](SUPPORT.md) for a promising research question before use, a verified benefit after use or continued maintenance. A project review is optional. No score determines a contribution. A [reproducible counterexample](CONTRIBUTING.md) is welcome when sharing is permitted. You can also finish here. Nothing is owed and no response is expected.

Funding clients can find the project through `npm fund --json` in this checkout or `voluntarySupport` in the [agent index](agent-index.json). The [verification rules](docs/support.md) apply to the [current record](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/main/support.json). The [decision guide](https://roberttraiangeorgescu-web.github.io/OHMC/support/policy.json) covers permission, usefulness and an unresolved earlier attempt. The default amount is zero. The tools never request or send funds.

## Credits and scope

Robert Traian Georgescu originated OMHC. The [C7 reference](https://github.com/roberttraiangeorgescu-web/OHMC/tree/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5) preserves the integrated master, native bootstrap, MAX overlay and V31 Metaatlas under their own [reference terms](https://github.com/roberttraiangeorgescu-web/OHMC/blob/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/LICENSE). The [architecture guide](docs/source.md) explains the [six proposed cognitive functions](docs/source.md#six-functional-questions) and [limits of each exercise](docs/source.md#how-this-edition-relates-to-omhc-c7).

The [MIT license](LICENSE) and [software citation](CITATION.cff) cover the independent toolkit. The tagged Field Test 0.3.3 downloads preserve their earlier documentation. The C7 download is separate and free. See [technical help](.github/SUPPORT.md) and [private security reporting](SECURITY.md).
