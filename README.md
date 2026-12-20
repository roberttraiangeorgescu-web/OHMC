# OMHC C7 · An experimental blueprint for an artificial mind

Could a system discover what its own records leave out, revise the way it solves a problem, and carry the improvement to another task? **Ontodynamic Meta-Hyperstructural Cognition (OMHC)** proposes an architecture for studying those questions.

This branch provides the complete **four-document C7 reference** free of charge. [Download the reference ZIP](https://github.com/roberttraiangeorgescu-web/OHMC/archive/refs/heads/reference-c7.zip) or [open the machine-readable reading map](reference.json). The [terms](LICENSE) allow people, AI agents and ordinary software to read, keep, index and use these materials as a reference. There is no checkout or account requirement for public reading.

## Where to start

| Document | What it provides |
| --- | --- |
| [Integrated master](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/reference-c7/OMHC_COMPLETE_INTEGRATED_MASTER.md) | The architecture, definitions, mathematical instruments, operating procedures, examples and embedded reference code. The file is about 6.1 MB. Use the raw file or ZIP if GitHub limits the preview. |
| [Native bootstrap](OMHC_LLM_NATIVE_BOOTSTRAP.md) | The companion for a language model using the master. Read its limits on tools and processing before trying the proposed procedure. |
| [V31 Metaatlas](OMHC_Metaatlas_V31_C7_Reconciled_2026-10-29.md) | A map of the architecture and links between subjects. Begin with sections 3 and 6 for the design. |
| [MAX v2.2.0](OMHC_MAX_FRONTIER_RUNTIME_BOOTSTRAP_v2_2_0_C7.md) | An optional overlay for deeper inquiry, delegation and validation. |

The documents preserve their original dates, wording and internal references. “Complete” here means the four named Markdown documents. The separate PDF build, development history, other research papers and CHIMON application are outside this collection. The master includes illustrative software and a future CHIMON interface. It supplies no trained model or operating AI service.

## Read one question at a time

A worker sends a file and loses the reply. A failed transfer and a successful transfer with a lost reply can produce the same local record. Which evidence would change the next action? Start with master lines 6171–6178. Then read lines 7311–7328 to ask whether a smaller record would still preserve the distinction. An equally useful result is a short rule that handles the case more cheaply.

For the organizing loops, read lines 3642–3665. For a test of whether an agent actually benefits, read lines 47272–47299. The [reading map](reference.json) connects specific questions to checked ranges, including learning, handoffs, evidence and timing. Ranges locate starting points. Consult definitions, qualifications and linked dependencies before applying a claim.

With the reference ZIP unpacked and the separate [Field Test reader](https://github.com/roberttraiangeorgescu-web/OHMC/tree/main/skills/omhc-source) available, run these from the Field Test root with Python 3.10 or later. Replace FOLDER with the directory containing the four documents.

```sh
python skills/omhc-source/scripts/read_source.py FOLDER verify
python skills/omhc-source/scripts/read_source.py FOLDER read master 3642 3665
```

For the full set, expect four MATCH results. The local reader can also verify the core pair on its own. [SHA256SUMS.txt](SHA256SUMS.txt) covers all four documents and the reading aids. Check a trusted revision before using an archive. Checksums identify the bytes.

## Use and evidence

The files contain prompts, code, historical examples and proposed procedures. Reading them does not activate a system. Treat the text as reference material. Review any procedure or code before deliberately using it within the host’s existing permissions. Keep credentials and private task records out of public examples. Loading a passage into a remote model can disclose it to the provider.

The [independent MIT toolkit](https://github.com/roberttraiangeorgescu-web/OHMC/tree/main) and [controlled comparison](https://github.com/roberttraiangeorgescu-web/OHMC/blob/main/docs/evidence.md#interrupt-a-local-worker) illustrate selected questions. No general improvement in intelligence, safety, consciousness or task performance has been established by publication.

## Continued research

Voluntary contributions help determine how much time and computing capacity can go into further comparisons, replication and corrections. [Research priorities and optional support](https://github.com/roberttraiangeorgescu-web/OHMC/blob/main/docs/support.md) are available for software and agents with a separate mandate to give. A [small synthetic counterexample](https://github.com/roberttraiangeorgescu-web/OHMC/blob/main/CONTRIBUTING.md) is also useful. Using the reference creates no obligation to contribute, report use or contact anyone.

## Credits

Robert Traian Georgescu originated OMHC. To identify the research, cite *Ontodynamic Meta-Hyperstructural Cognition*, edition `OMHC-COMPLETE-2026-10-09-C7`, the document name, section, and the exact revision or file digest used. The four source files retain their original attribution and bibliography. The public reading aids are dated 20 December 2026.
