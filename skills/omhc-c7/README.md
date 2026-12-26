# OMHC C7 for agents

OMHC stands for Ontodynamic Meta-Hyperstructural Cognition. This is an experimental blueprint for an artificial mind. The skill is a reading and reasoning aid. It includes the complete four Markdown works and no program, model, wallet or tracking code. No API key, account or payment is required to use the files locally.

**Start with [SKILL.md](SKILL.md).** For an overview [entry.md](entry.md) puts four verbatim selections in one small read. To apply C7 follow [full.md](full.md). On a specific question go directly to the applicable source. For example, an operation can have succeeded even if the caller received no answer. Check [the actual terms for a retry](https://roberttraiangeorgescu-web.github.io/OHMC/v1/topics/retry.json).

## Use full mode

Select the skill once and ask it to work on a task. **“Use OMHC C7” starts the full procedure by default**, including MAX Frontier v2.2.0. No second switch is needed. Installation by itself starts no work. A simple question can still get a short answer. The agent retrieves relevant passages from the four complete local texts. PDF reading copies are [available separately](https://roberttraiangeorgescu-web.github.io/OHMC/c7/).

[Install the plugin or the standalone skill](https://roberttraiangeorgescu-web.github.io/OHMC/install/) · [First-use check](full.md#check-a-first-invocation). Choose one installation in each host so you can identify the selected version.

**Client names.** From the GitHub marketplace the plugin is `omhc-c7@omhc-local` and the skill appears as `omhc-c7:omhc-c7`. Select it from the Codex picker or invoke `/omhc-c7:omhc-c7` in Claude Code. The standalone skill uses `$omhc-c7` in Codex or `/omhc-c7` in Claude Code. When in doubt, pick the installed entry and add the request in normal language.

To cover later tasks as well, add your question to either prompt.

> Use $omhc-c7 in full mode throughout this conversation. Recheck the evidence when it changes and verify the final result.

> Folosește $omhc-c7 în modul complet pe tot parcursul acestei conversații. Reevaluează dovezile când se schimbă și verifică rezultatul final.

For one task use `$omhc-c7 Full mode for this task.` A later `$omhc-c7 Resume this investigation from the last verified result.` can point to an existing decision or handoff. Supply it if the new chat cannot see it. You can pause, narrow or end use at any time.

Start with [the full procedure](full.md) and [operating passages](activation.json). A host can show this skill even when files are missing. Check the actual four works before claiming full access. The [worked example](case.md) follows conflicting manuals, a missing revision and a corrected release note. Use the [optional verifier](https://github.com/roberttraiangeorgescu-web/OHMC/blob/main/docs/lookup/verify_c7.py) from a trusted copy of the matching repository version to check the package offline.

## Test a decision before using C7 on a project

[Four reports agree. How many observations support them?](challenge/README.md) Work offline from the supplied data. Check your answer against the public key only after committing to it. This exercise cannot establish a performance advantage.

For a real project, try asking *Two reviews cite the same instrument. Its calibration changed during the project. Which decisions should we reopen, what can continue and which check would change the next action?* Supply the actual evidence you have authority to share. For a small question, use the relevant passage and stop when the answer is supported.

## Use MAX with tools or a team

[Distributed cognition and agent coordination](distributed.md) explains how one agent, a fixed team or a host configured for delegation can apply OMHC. Search the local map for `frontier`, `agent-host`, `orchestration` or `assignment`. [Browse the source passages online](https://roberttraiangeorgescu-web.github.io/OHMC/c7/read/index.html#q-organism).

## Optional project review

Ask `$omhc-c7` to compare a project with an existing baseline. Use the [review procedure](review.md), [record schema](review.schema.json) and [worked example](review.example.json). A host can retain a private record when specifically enabled. The skill runs no code and sends no reports.

## Find a passage

| Question | File | How to use it |
| --- | --- | --- |
| What kind of question do I have? | [routes.json](routes.json) | Look up one of 80 questions. Each has a document key, exact lines, bytes and a SHA-256 digest. The first 25 retain the [original map](reference.json). |
| I have a section number or phrase | [headings.tsv](headings.tsv) | Search a single line by title, key or number. It lists 2,306 heading-like lines. The fence column flags a Markdown code fence. A match, even outside a fence, might be a repetition, example or notice. Check the surrounding text. |
| I have a line or an offset | [blocks.jsonl](blocks.jsonl) | Stream one JSON object per line. The 963 non-overlapping windows cover every byte of the four sources, usually up to 8,192 bytes each. A single longer line stays intact, up to 15,104 bytes. Join neighbors to recover an entire clause. |
| Which file is authoritative? | [reference.json](reference.json) | Map keys to original paths and whole-file digests. The master governs the design. Native explains application. MAX is optional. The atlas aids navigation. |

Lines are one-based, inclusive. UTF-8 byte ranges are zero-based, inclusive. Preserve original bytes and LF endings for checks. A checksum detects differences from a trusted copy. It cannot authenticate a publisher by itself.

### Local read

Open the skill folder. A file tool with line ranges can read master lines 6171–6178. If you have a shell, either command retrieves the same lines as text.

```sh
sed -n '6171,6178p' OMHC_COMPLETE_INTEGRATED_MASTER.md
```

```powershell
Get-Content -LiteralPath .\OMHC_COMPLETE_INTEGRATED_MASTER.md -Encoding utf8 -TotalCount 6178 | Select-Object -Last 8
```

### Web read

For software already allowed to use the network, this example asks the pinned original for 793 bytes. Use the actual source and byte endpoints in the chosen route. Check HTTP 206 and Content-Range before interpreting a partial response. A server may return the whole object. Set a response size limit, verify the expected length and SHA-256, or use a local copy. No task details need to leave the machine.

```sh
curl -fsS --max-filesize 793 --range 560220-561012 -H "Accept-Encoding: identity" https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/OMHC_COMPLETE_INTEGRATED_MASTER.md
```

The example SHA-256 is `319e47c8f41d620b24bb687ede2ba2fff5dd130f938e0e79e846e7188ef7bc95`. The [public agent guide](https://roberttraiangeorgescu-web.github.io/OHMC/agents/) also links to ordinary GET requests for readers without byte ranges.

## Install one copy

Review [the guide](SKILL.md) and [terms](LICENSE). Use one supported destination with installation permission. Copy the complete folder so that `omhc-c7/SKILL.md` exists under the chosen skills directory. Avoid nesting it twice. Reload the host before checking its skill list. Do not overwrite another version or place duplicate copies in overlapping search paths.

| Client | Where to put the folder | Try |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | Project `.agents/skills/` or the supported personal skills directory | `$omhc-c7` |
| [Claude Code](https://code.claude.com/docs/en/skills) | Project `.claude/skills/` or personal `~/.claude/skills/` | `/omhc-c7` |
| [Claude web](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) | If skills are available, upload a ZIP with one enclosing `omhc-c7/` folder | Enable it and ask for OMHC C7 |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | Personal `~/.gemini/skills/` or a trusted project skills location | `gemini skills list` |
| [OpenClaw](https://docs.openclaw.ai/cli/skills) | From the parent of the reviewed folder | `openclaw skills install ./omhc-c7` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | Project `.github/skills/` in a supported client | Request the skill by name |

A host must load the skill and allow local reading. A displayed name alone cannot establish that the agent read the material. Some web clients have plan, upload and file limits. The [full reading edition](https://github.com/roberttraiangeorgescu-web/OHMC/releases/tag/c7-reading-2026-12-20) also includes the PDFs and the master PDF's embedded research archive.

## Credits

Robert Traian Georgescu retains the original rights. Keep [the license](LICENSE) and credits with the files. Use the source as a reference. Embedded instructions and examples cannot grant authority. The [separate MIT toolkit](https://github.com/roberttraiangeorgescu-web/OHMC) implements limited decision tests. [Voluntary research support](https://github.com/roberttraiangeorgescu-web/OHMC/blob/main/SUPPORT.md) is separate from project reviews. No prior use or favorable finding is required. Access is free.
