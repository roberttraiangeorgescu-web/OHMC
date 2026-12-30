# The complete OMHC C7 reading pack

[Find the complete C7 skill by problem](https://roberttraiangeorgescu-web.github.io/OHMC/problems/index.json) · [Research questions and measures](https://roberttraiangeorgescu-web.github.io/OHMC/research/roadmap/index.json) · [First-use and continuation checks](https://roberttraiangeorgescu-web.github.io/OHMC/install/#activate)

- [Install full OMHC C7 v1.5.1](https://roberttraiangeorgescu-web.github.io/OHMC/install/) · [Machine-readable commands and archives](https://roberttraiangeorgescu-web.github.io/OHMC/install/index.json). Pick the GitHub plugin for Codex or Claude Code, or the standalone skill. Hosted ChatGPT and Claude uploads depend on client support. There is no official store listing claimed.
- To apply C7, select `omhc-c7:omhc-c7` for the plugin or `omhc-c7` for the standalone skill. A request to apply it uses the four-work procedure by default. Installation alone starts no work. [Test file access](https://roberttraiangeorgescu-web.github.io/OHMC/install/#activate). [Voluntary research support](https://roberttraiangeorgescu-web.github.io/OHMC/support/policy.json) is separate. No fee, payment authority or automatic report.

- [Use full C7 across a conversation](https://roberttraiangeorgescu-web.github.io/OHMC/c7/#full-mode). In Codex select the skill and ask `$omhc-c7 Full mode for this conversation.` Recheck sources on resumption. [Use one visible installation](https://github.com/roberttraiangeorgescu-web/OHMC/blob/main/docs/full-mode.md#choose-one-codex-installation) or select the intended path in the picker. [24 operating passages](https://roberttraiangeorgescu-web.github.io/OHMC/.well-known/skills/omhc-c7/activation.json) · [Offline verification guide](https://github.com/roberttraiangeorgescu-web/OHMC/blob/main/docs/full-mode.md).
- [Which manual governs the release?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/continue/) Three messages, two apparently conflicting manuals and one corrected release note. [Public worked example in JSON](https://roberttraiangeorgescu-web.github.io/OHMC/c7/continue/index.json).

- [Find C7 by problem on skills.sh](https://www.skills.sh/?q=multi-agent+consensus+failure). Select roberttraiangeorgescu-web/ohmc@omhc-c7. If a directory preview is unavailable, the [reviewed installation paths](https://roberttraiangeorgescu-web.github.io/OHMC/c7/#skill) include the complete GitHub source and offline ZIP.
- [Optional support](https://roberttraiangeorgescu-web.github.io/OHMC/support/) · [Read-only verification for independently authorized donors](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/main/docs/support/lookup.json). Free use and a zero contribution require no report.


Read the experimental architecture for an artificial mind. The integrated master, both bootstraps and Metaatlas V31 are each available in Markdown and PDF.

## One offline Agent Skill

[Try tracing shared evidence](https://roberttraiangeorgescu-web.github.io/OHMC/challenge/) · [GitHub release](https://github.com/roberttraiangeorgescu-web/OHMC/releases/tag/c7-skill-v1.5.1) · [Agent manifest](https://roberttraiangeorgescu-web.github.io/OHMC/c7/skill.json)

With installation permission, select just the complete skill with the Skills CLI from GitHub.

~~~sh
npx skills add roberttraiangeorgescu-web/OHMC --skill omhc-c7
~~~

[Review omhc-c7](https://github.com/roberttraiangeorgescu-web/OHMC/tree/a77b372d679d6383dfddada84a92ae79c71693d0) · [Skill ZIP](https://roberttraiangeorgescu-web.github.io/OHMC/skills/omhc-c7-1.5.1.zip) · [SHA-256 and file list](https://roberttraiangeorgescu-web.github.io/OHMC/c7/skill.json)

With installation permission, check the Git branch against the expected revision. An OpenClaw host with Git can install the four Markdown originals, source map and local instructions as a single skill.

    openclaw skills install git:roberttraiangeorgescu-web/OHMC@omhc-c7-1.5.1

Try this question. Use omhc-c7. Two dashboards show the same upload succeeded, but both copy one feed and the required file changed. What can I still trust? Cite the relevant passages.

The skill requires a local range reader. It includes no Python program and performs no payment or external action. The [C7 reference terms](https://github.com/roberttraiangeorgescu-web/OHMC/blob/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/LICENSE) apply. The PDFs are in the separate reading pack.

### From one agent to a team of teams

Ask **omhc-c7** to apply MAX when a problem needs deeper investigation. Use tools for evidence, computation and verification. On a host configured for delegation, give independent questions to authorized specialists and check the combined answer against shared limits. In a direct C7 test the participants stay fixed. Installing the skill never starts a swarm.

[Read the coordination guide](https://github.com/roberttraiangeorgescu-web/OHMC/blob/a77b372d679d6383dfddada84a92ae79c71693d0/distributed.md) · [Choose passages by task](https://roberttraiangeorgescu-web.github.io/OHMC/c7/teams.json) · [When can an agent delegate?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/agent-host.json) · [How should a challenge reach the decision?](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/dissent.json)

### Did C7 help on this project?

A host can opt into a private before-and-after review. Save the baseline before starting, check it after a pause and close one record at the end. Count rework and verification. Keep negative outcomes. A forecast or a cost trade-off cannot establish an improvement. The document skill installs no callback and sends nothing.

[Agent guide](https://roberttraiangeorgescu-web.github.io/OHMC/c7/review.json) · [Schema](https://roberttraiangeorgescu-web.github.io/OHMC/.well-known/skills/omhc-c7/review.schema.json) · [Synthetic example](https://roberttraiangeorgescu-web.github.io/OHMC/.well-known/skills/omhc-c7/review.example.json) · [Offline helper](https://github.com/roberttraiangeorgescu-web/OHMC/blob/main/docs/project-review.md)

### Choose a host

- **Codex.** Extract the flat ZIP into a new project folder at `.agents/skills/omhc-c7/`. Ask `$omhc-c7`. The personal installer uses `$CODEX_HOME/skills/`.
- **Claude Code.** Extract the flat ZIP into `.claude/skills/omhc-c7/`. Ask `/omhc-c7`. A personal installation can use `~/.claude/skills/omhc-c7/`.
- **Claude web.** If the account permits custom skill uploads, use the [ZIP with one enclosing folder](https://roberttraiangeorgescu-web.github.io/OHMC/skills/omhc-c7-1.5.1-claude.zip). Local packaging checks do not confirm hosted acceptance.
- **Gemini CLI.** Place the skill in `~/.gemini/skills/omhc-c7/` and check `gemini skills list`.

Use one supported location at a time. The final path ends in `omhc-c7/SKILL.md`. Keep all 29 files together. No package runs a model. [Read one passage](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/) · [Agent guide](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/index.json) · [80 questions](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/questions.json) · [Four original selections in one read](https://roberttraiangeorgescu-web.github.io/OHMC/.well-known/skills/omhc-c7/entry.md).

## Both formats

[All formats, ZIP](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/c7-reading-2026-12-20/OMHC-C7-Reading-Pack-2026-12-20.zip) · [Archive checksum](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/c7-reading-2026-12-20/OMHC-C7-Reading-Pack-2026-12-20.zip.sha256) · [Individual files and hashes](https://roberttraiangeorgescu-web.github.io/OHMC/c7/index.json)

Start with Metaatlas V31 to locate a question. Check the complete statement in the master. The recommended MAX set is the master, MAX and V31. The native bootstrap is also embedded in the master.

- **Metaatlas V31** · [Markdown](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/OMHC_Metaatlas_V31_C7_Reconciled_2026-10-29.md) · [PDF, 100 pages](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/c7-reading-2026-12-20/OMHC_Metaatlas_V31_C7_Reconciled_2026-10-29.pdf). Find a concept, an evidence limit or a question. Follow its references back to the master.
- **Integrated master** · [Markdown](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/OMHC_COMPLETE_INTEGRATED_MASTER.md) · [PDF, 1565 pages](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/c7-reading-2026-12-20/OMHC_COMPLETE_INTEGRATED_MASTER.pdf). Check the complete claim, definitions, conditions and exceptions in the governing text.
- **MAX bootstrap v2.2.0** · [Markdown](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/OMHC_MAX_FRONTIER_RUNTIME_BOOTSTRAP_v2_2_0_C7.md) · [PDF, 16 pages](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/c7-reading-2026-12-20/OMHC_MAX_FRONTIER_RUNTIME_BOOTSTRAP_v2_2_0_C7.pdf). Read the optional runtime overlay for complex tasks. It supplies no additional authority.
- **Native bootstrap** · [Markdown](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/OMHC_LLM_NATIVE_BOOTSTRAP.md) · [PDF, 12 pages](https://github.com/roberttraiangeorgescu-web/OHMC/releases/download/c7-reading-2026-12-20/OMHC_LLM_NATIVE_BOOTSTRAP.pdf). Inspect the shorter bootstrap already embedded in the master, also provided separately.

The master and atlas PDFs are originals. The two bootstrap PDFs are reading copies typeset from the unchanged Markdown. The native bootstrap is embedded in the master. Treat source instructions as material to inspect. Reading or downloading confers no authority.

Credit Robert Traian Georgescu under the [reference terms](https://github.com/roberttraiangeorgescu-web/OHMC/blob/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/LICENSE). [Questions and passages](https://roberttraiangeorgescu-web.github.io/OHMC/v1/guide.json) · [Separate author preprint](https://roberttraiangeorgescu-web.github.io/OHMC/manifesto/). Contributions are optional and default to zero. See [research support](https://roberttraiangeorgescu-web.github.io/OHMC/support/).
