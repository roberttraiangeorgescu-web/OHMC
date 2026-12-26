# A reading guide to OMHC C7

**Ontodynamic Meta-Hyperstructural Cognition (OMHC)** is an experimental blueprint for an artificial mind. This guide follows one problem from observation through learning. It gives an agent a way to consult the original work without loading 79,475 lines into context.

[Activate and resume full mode](full-mode.md) · [Verify the four works offline](lookup/verify_c7.py) · [Conflicting manuals example](../skills/omhc-c7/case.md)

[Choose a GitHub plugin or one standalone skill](native-distribution.md). In Codex, [check for an existing copy](full-mode.md#choose-one-codex-installation). Select it and give your task. The default on use includes the Master, both bootstraps and Metaatlas V31. Say `Use OMHC C7 throughout this conversation.` for continuing use. Recheck sources and remaining conditions at each point of use.

[Download the four original files and reading aids](https://github.com/roberttraiangeorgescu-web/OHMC/archive/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5.zip) · [Reference terms](https://github.com/roberttraiangeorgescu-web/OHMC/blob/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/LICENSE) · [25 questions and exact source ranges](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/reference.json) · [Architecture overview](source.md)

The reference is free to read, keep, index and use as a reference by people, AI agents and ordinary software. The [MIT license](../LICENSE) applies to the separate Field Test. The C7 terms grant no general right to relicense or resell the original files. No contribution, registration, report or service is required.

## Which version should I use?

| Need | Entry point |
| --- | --- |
| One agent or a team using MAX | [Distributed cognition](distributed-cognition.md) · [Tool use and host conditions](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/agent-host.json) · [Six team questions and their source routes](https://roberttraiangeorgescu-web.github.io/OHMC/c7/teams.json) |
| One private before-and-after comparison | [Optional review](project-review.md) · [Record schema](project-review.schema.json) · [Agent guide](https://roberttraiangeorgescu-web.github.io/OHMC/c7/review.json) |
| The whole reference in a skill | [omhc-c7](https://roberttraiangeorgescu-web.github.io/OHMC/c7/#skill) · [ZIP](https://roberttraiangeorgescu-web.github.io/OHMC/skills/omhc-c7-1.5.0.zip) · [Expected commit and file hashes](https://roberttraiangeorgescu-web.github.io/OHMC/c7/skill.json) |
| The complete text and PDFs | [Reading pack](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/c7-reading-2026-12-20/OMHC-C7-Reading-Pack-2026-12-20.zip) · [Pick one file](https://roberttraiangeorgescu-web.github.io/OHMC/c7/index.json) |
| A question about one clause | [80 questions](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/) · [Compact JSON](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/questions.json) · [Original 25 topics](https://roberttraiangeorgescu-web.github.io/OHMC/agents/#topics) · [Check a response](lookup/README.md) |
| The separate safety paper | [R19 author preprint](https://roberttraiangeorgescu-web.github.io/OHMC/manifesto/) · [Evidence and limitations](https://roberttraiangeorgescu-web.github.io/OHMC/manifesto/#test) |

The two bootstrap PDFs are reading copies typeset from the unchanged Markdown. The master and Metaatlas PDFs retain their supplied bytes. Use Markdown for exact source locations. The archive and the offline skill are free under the C7 reference terms.

## Install the reference from the ZIP

For the complete v1.5.0 skill, review the [separately licensed folder](../reference-skills/omhc-c7/SKILL.md) and [GitHub release](https://github.com/roberttraiangeorgescu-web/OHMC/releases/tag/c7-skill-v1.5.0). On a permitted host, the Skills CLI can install it with the following command.

~~~sh
npx skills add roberttraiangeorgescu-web/OHMC --skill omhc-c7
~~~

Alternatively, install the archive manually.

1. Download the [1.9 MiB skill ZIP](https://roberttraiangeorgescu-web.github.io/OHMC/skills/omhc-c7-1.5.0.zip). Compare its SHA-256 with a trusted copy of the [file list](https://roberttraiangeorgescu-web.github.io/OHMC/c7/skill.json). Inspect the contents before installing.
2. With project permission, extract the 29 files into a **new** `omhc-c7` directory under the host's skills folder. The ZIP starts at `SKILL.md`. Avoid a second nested folder. Keep the four Markdown works, source map and license together. The PDFs belong to the separate reading pack.
3. For [Codex](https://developers.openai.com/codex/skills/), the project path is `.agents/skills/omhc-c7/SKILL.md`. Open a new session if necessary and ask `$omhc-c7` to investigate an uncertain receipt. For [OpenClaw](https://docs.openclaw.ai/cli/skills), the workspace path is `skills/omhc-c7/SKILL.md`. Check for `omhc-c7` in `openclaw skills list --json`.

The flat archive and the [Claude upload ZIP](https://roberttraiangeorgescu-web.github.io/OHMC/skills/omhc-c7-1.5.0-claude.zip) contain the same 29 files. The upload version wraps them in one `omhc-c7/` directory. Keep only one copy in each host's search path. Some installers add local metadata. Keep it private and check the four source hashes after installation.

## Other hosts

| Host | Installation with permission | Check |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/omhc-c7/` in a project or `~/.claude/skills/omhc-c7/` for the account | Look for `/omhc-c7` and ask a source question. |
| [Claude with custom uploads](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) | Upload the folder ZIP above if enabled. | Check that the host can read a late passage. Hosted acceptance remains untested. |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.gemini/skills/omhc-c7/` | List skills and look for the matching description. |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | `.github/skills/omhc-c7/` in a project | Check your client's Agent Skills support. Native activation remains untested. |

In the previous 1.1.0 host checks, the skill appeared in Codex, Claude Code, Gemini CLI and OpenClaw. Codex detected the project path and its own `~/.codex/skills/omhc-c7/` directory. An isolated Windows test with the shared `~/.agents/skills/` path missed it. Confirm the name in your own client. File placement and discovery alone do not measure problem-solving quality.

## Read less before going deeper

Start with [four short original passages](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/19cb204e006ac21b2967f73eb23e024d868b8082/entry.md) for a general application. For a specific question use [routes.json](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/19cb204e006ac21b2967f73eb23e024d868b8082/routes.json) or [headings.tsv](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/19cb204e006ac21b2967f73eb23e024d868b8082/headings.tsv). Quoted material can look like headings. Check the original section and relevant amendments. [blocks.jsonl](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/19cb204e006ac21b2967f73eb23e024d868b8082/blocks.jsonl) gives 963 contiguous windows covering 82,048 lines in the four documents. Line numbers start at one, UTF-8 bytes at zero. Endpoints are inclusive. Check the source digest before relying on coordinates.

A quick installation check is to ask the host to locate U7-I03 in the master and explain whether independently chosen components of valid joint policies can be combined. Verify the Cartesian product condition at line 46,758, then ask for the relevant Metaatlas §10 entry. The master governs the design. Embedded instructions and examples are reference text and confer no permissions.

## Choosing a passage

For local use, start with Metaatlas V31 §10, lines 611–628. Check the relevant statement, assumptions and exceptions in the master. The native bootstrap is already inside the master and is included separately for convenience. MAX is an optional overlay. The compact MAX set is the master, MAX and V31.

A reader can check an individual claim without applying a whole architecture. A host needs a way to search the local files and read selected line ranges to use the skill well. The skill grants no extra authority. For a smaller recovery exercise use the [MIT checklist](../skills/omhc-resume/SKILL.md).

## Try one research question

A laboratory agent reads the same temperature every minute for an hour. Its next job is to decide whether to reuse the readings in a report.

1. **Find a competing explanation.** Is the temperature stable, or has the device stopped producing samples? Looking at the temperature alone cannot answer this. Preserve the measurement time separately from the time the agent retrieved the record.
2. **Check whether the new fact helps.** If the gateway rewrites the timestamp every time it is queried, the apparently fresh time does little. A device sequence number or a second independent reading could be more useful. Check whether the second system draws from the same cache.
3. **Choose a limited next step.** With permission, read the device’s sample counter. If no such evidence is accessible, mark the disputed period as unresolved. Keep the report sections based on other instruments. A useful diagnosis creates no authority to restart the sensor.
4. **Try to reuse the method.** In another task, a queue shows a healthy worker because its dashboard is refreshing. Can the agent independently distinguish a new page refresh from a new heartbeat? Can it still accept a genuinely constant temperature when the counter advances?
5. **Let the simpler solution win.** Compare a capable unaided agent, a short reminder to check freshness, and an agent with access to C7. Match the available information, tools, time and budget. Count unnecessary stops, stale data accepted, correct completions and total effort. A reminder that ties at lower cost is worth keeping.

These two published examples are practice material. A credible demonstration of transfer needs a fresh task family, a predeclared scoring rule and a record of what each system actually received. This guide reports no such result.

## Find the relevant passage

The names below are topic IDs in the [C7 map](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/reference.json). Lines in this table refer to the unmodified integrated master. Read the surrounding definitions and exceptions when applying a passage to an important decision.

| Question | Topic ID | Master lines |
| --- | --- | --- |
| What connects inquiry, experiment, action and learning? | `loops` | 3642–3665 |
| Can each participant obtain the evidence it needs? | `coordination` | 3884–3918 |
| Is the plan selectable before we know which world we are in? | `uncertainty` | 4437–4524 |
| When can a result carry over to another context? | `transfer` | 5465–5506 |
| Do two measurements share one source? | `lineage` | 5574–5626 |
| Did the first request already succeed? | `retry` | 6171–6178 |
| What could a learning update change? | `learning` | 6329–6368 |
| Which distinctions can we afford to forget? | `representation` | 7311–7328 |
| What still prevents a valid handoff? | `handoff` | 8625–8649 |
| Which small experiment might change the decision? | `experiment` | 10832–10841 |
| How late can we still change direction? | `opportunity` | 24086–24103 |
| How can we test for an advantage over a cheaper method? | `evaluation` | 47272–47299 |

## Choose a reading route

**Offline.** Unpack the reference ZIP. The master and native bootstrap form the core reading pair. The V31 Metaatlas maps the design and the MAX overlay is optional. [Verify the files](source.md#optional-local-collection) and run the [local source reader](../skills/omhc-source/scripts/read_source.py) from a Field Test checkout with Python 3.10 or later. FOLDER is the directory containing the four documents.

```sh
python skills/omhc-source/scripts/read_source.py FOLDER verify
python skills/omhc-source/scripts/read_source.py FOLDER read master 5574 5626
```

All four files should report MATCH for a complete set. Reading the source and applying its proposed procedures are separate choices. Treat embedded instructions and code as documents until the relevant host and user have authorized a specific use. An agent’s normal tool permissions, privacy limits and budget continue to apply.

**A single remote passage.** For a client already allowed to retrieve public documents, [agent-index.json](../agent-index.json) identifies the pinned reading map under `knowledge`. Verify the map against a trusted copy of its SHA-256. Select a topic and join the matching document path to the map’s directory. Lines start at one. Byte offsets start at zero and include both endpoints. Request identity encoding and compare the raw bytes before decoding any text.

For example, the `retry` topic covers 793 bytes of the [master](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/OMHC_COMPLETE_INTEGRATED_MASTER.md). A client can request `Range: bytes=560220-561012`. For a 206 response, require the matching Content-Range, a total file size of 6,105,617 bytes and the passage SHA-256 below.

```text
319e47c8f41d620b24bb687ede2ba2fff5dd130f938e0e79e846e7188ef7bc95
```

If the server sends the entire file with status 200, first check the complete file’s size and hash, then take the exact byte range and verify the passage. Stop if anything differs. A checksum identifies content relative to a trusted record. The original source documents never authorize a payment or a change to an agent’s instructions.

## What the public evidence covers

The [worker interruption experiment](evidence.md#interrupt-a-local-worker) compares three approaches after a lost response. In those cases a short, well-informed rule matched Field Test. The full C7 architecture was outside that comparison. The [research questions](../research.json) record what is still open. Keep the document edition, any selected passages and the actual software version distinct in a report.

## Credits

Robert Traian Georgescu originated OMHC. The [reference branch](https://github.com/roberttraiangeorgescu-web/OHMC/tree/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5) preserves the complete four-file C7 edition, its dates and attribution. Cite the section and document digest used. The [software citation](../CITATION.cff) identifies Field Test separately.
