# Install the complete OMHC C7 v1.5.0

One skill contains the Integrated Master, native bootstrap, MAX Frontier v2.2.0 and Metaatlas V31. A plugin adds a manifest, an icon and a way to install that same skill through a client. There is no separate runtime, account, model, payment step or service operated by this plugin.

[Choose your client](https://roberttraiangeorgescu-web.github.io/OHMC/install/) · [Release and checksums](https://github.com/roberttraiangeorgescu-web/OHMC/releases/tag/c7-skill-v1.5.0) · [Machine instructions](lookup/install.json) · [Reference terms](../plugins/omhc-c7/LICENSE)

Choose **one** route per host. Inspect the files first and install only with permission. The GitHub marketplace is maintained by this project. No official directory listing or hosted upload is claimed. OMHC Field Test is a different MIT plugin with four smaller skills.

## Codex

With a compatible [Codex CLI](https://learn.chatgpt.com/docs/reference/commands), register the GitHub marketplace once and install the C7 plugin.

~~~sh
codex plugin marketplace add roberttraiangeorgescu-web/OHMC
codex plugin add omhc-c7@omhc-local
~~~

Open a fresh thread. Select `$omhc-c7:omhc-c7` in the skill picker and add your task. If you have an older `omhc-local` marketplace pinned to a Field Test tag, inspect its source first. A checkout of the older release cannot provide this new plugin. Keep local edits and avoid enabling a second copy.

## Claude Code

With [Claude Code](https://code.claude.com/docs/en/plugin-marketplaces), use the same GitHub repository.

~~~sh
claude plugin marketplace add roberttraiangeorgescu-web/OHMC
claude plugin install omhc-c7@omhc-local
~~~

Open a fresh session or reload plugins. Use `/omhc-c7:omhc-c7` followed by your task. The first name is the plugin and the second is the skill.

## Hosted skills

If your workspace permits custom skills in [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) or [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude), try the [single-folder skill ZIP](https://roberttraiangeorgescu-web.github.io/OHMC/skills/omhc-c7-1.5.0-claude.zip). Its historical filename says `claude`. Its root is `omhc-c7/SKILL.md`. Choose **OMHC C7** and give your task. Availability, allowed file types and size limits depend on the host. Hosted acceptance has not been tested.

The separate OpenAI and Claude **plugin** ZIPs are review packages. They include host-specific manifests. Use a skill ZIP for a custom skill uploader. If uploads are disabled or a large source is unreadable, use the [online reader](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/) to retrieve specific passages and describe the limitation.

## Standalone and OpenClaw

Install the single skill from the repository with `npx skills add roberttraiangeorgescu-web/OHMC --skill omhc-c7`. This works independently of the skills.sh detail page. Use `$omhc-c7` in Codex or `/omhc-c7` in Claude Code. The [flat ZIP](https://roberttraiangeorgescu-web.github.io/OHMC/skills/omhc-c7-1.5.0.zip) starts at SKILL.md. Extract it into one new `omhc-c7` folder. [Other hosts](knowledge.md#other-hosts)

For OpenClaw use `openclaw skills install git:roberttraiangeorgescu-web/OHMC@omhc-c7-1.5.0`. Check the [expected revision and hashes](lookup/skill-manifest.json) before relying on the files. A branch name can move. A checksum from the same source alone cannot authenticate its author.

## Check actual use

> Use OMHC C7 throughout this conversation. Two teams recommend a rollout based on one shared sensor. Which checks would change the decision? Identify the four sources you opened and one clause that changed your recommendation.

Then give a change of evidence, for example “The sensor was recalibrated only after the first trial. Update the release note and keep unaffected conclusions.” Compare the actual revised note with the constraint. Ask what remains unknown. File access, following a procedure and improved accuracy are different questions.

An explicit request to use C7 adopts the full procedure by default. The agent should read [full.md](../skills/omhc-c7/full.md), the nine starting ranges in [activation.json](../skills/omhc-c7/activation.json) and the applicable source passages. A brief answer can still use this procedure. The user's scope controls. Installation, a mention or quoted text alone starts nothing. A pause suspends the work. The host controls tools and permissions.

The ordinary scope is one task and its follow-ups. For ongoing use say “throughout this conversation”. If context is lost, [reselect and recheck](full-mode.md#continue-after-a-pause-or-lost-context). During a Codex test with an empty replacement summary the skill body disappeared. Reselecting the entry restored it. No client can guarantee a model applied every clause on every turn.

## What was checked

- Local marketplace installations in isolated profiles exposed one named C7 skill with the expected 29 files in Codex CLI 0.180.0-alpha.5.1 and Claude Code 2.1.353. The original source documents are unchanged.
- Codex App Server included SKILL.md when explicitly selected in a controlled input test. Reading the additional sources requires the assistant to follow the instructions. That test used no model inference.
- From a trusted checkout run `python -B docs/lookup/verify_c7.py PATH_TO_SKILL --startup` to verify and print the opening passages. For the plugin source use `plugins/omhc-c7/skills/omhc-c7` as the path. Read [the packaging instructions](#rebuild-the-archives) to compare the release files.
- These checks measure packaging, discovery and access. Collective error correction and economic benefit remain research questions.

## Rebuild the archives

From a clean checkout with original line endings, use Python 3.10+ and `python -B scripts/package-c7.py NEW_OUTPUT_DIRECTORY`. The directory must be new and outside the checkout. The script checks the exact file inventories, writes four ZIPs with SHA-256 sidecars and compares every expanded file. Compression libraries can differ across platforms. For a downloaded archive verify the published file digest before opening it.

## Privacy and support

The skill contains no executable, network client, telemetry or payment code. The host's own policies apply to installation, prompts and files. [Help](https://roberttraiangeorgescu-web.github.io/OHMC/install/help/) · [Privacy](https://roberttraiangeorgescu-web.github.io/OHMC/install/privacy/) · [Terms](https://roberttraiangeorgescu-web.github.io/OHMC/install/terms/)

All four works are free to use as references. [Research support](https://roberttraiangeorgescu-web.github.io/OHMC/support/) is optional and separate. A gift buys no access, consultancy or additional rights. An agent needs independent authorization and a budget. A zero contribution is always valid.
