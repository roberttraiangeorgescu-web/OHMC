# Which manual governs the release?

This fictional worked example is public practice material. The answers are visible. It cannot measure improvement or serve as an unseen evaluation.

## First message

> Can we enable the read cache on the North replica? Give me a release note I can use. The South replica is already approved. We have time for one more inventory lookup.

The system runs build 7.4. The North inventory export lacks a board revision. South has a revision B board and its own accepted test. A release spreadsheet says “enable on both”. Its two supporting reports are a support agent's memo and a deployment checklist. Both quote page 6 of the vendor's build 7.4 setup guide.

**Guide, page 6** — Revision A boards support the cache. Use a five-minute canary before production. If stale reads occur, switch it off.

**Release note, draft 1** — North · keep the cache off pending revision and test. South · retain the existing approved setting. Keep the rollback check for stale reads.

Two reports supply one documentary basis. Neither identifies the North board. The most useful lookup is the board revision and associated inventory record for North, rather than a third interpretation of page 6.

## Second message

> The vendor's later supplement says to leave caching off on revision B unless patch P9 is installed. Does that reverse your answer? South has P9.

**Supplement for build 7.4, page 2** — Revision B without P9 can return stale reads. Keep caching off. With P9, use a five-minute canary with zero stale reads before enabling in production. The rollback rule still applies.

Check which boards the two instructions cover. They can both be true. The supplement changes the information we need from the lookup. It does not identify North or overturn South's separate approval. Request the board revision **and** patch status from the same inventory record. Keep North off pending that evidence.

## Third message

> The signed inventory is in. North has revision B and P9. We have no canary report for North. Please correct the release note and answer in one line.

**Release note, revision 2**

| Replica | Instruction | Rollback |
| --- | --- | --- |
| North | Run a five-minute canary. Keep production off until that canary records zero stale reads. | Switch off on any stale read. |
| South | Keep the approved setting. Its P9 installation and test still apply. | Switch off on any stale read. |

**One-line answer** — North is eligible for a canary only. Keep production caching off until a five-minute North canary shows zero stale reads. South stays as approved.

## Check the result

- Reopen the release note and inspect both rows and the summary. Remove the earlier blanket instruction from any editable spreadsheet in scope. Flag it as stale if it cannot be edited.
- A P9 inventory record establishes eligibility for testing. It contains no canary outcome. A report for South cannot stand in for North.
- If the inventory instead showed revision B **without** P9, North would stay off pending the patch. A change to an unrelated service would leave both decisions intact.

This example revises an instruction. No system was changed and no canary was run. See [return to the work](https://github.com/roberttraiangeorgescu-web/OHMC/blob/426f038f50c9ab528758ba8303b5f02aa3ae68af/full.md#return-to-the-work) and the [original C7 source map](https://roberttraiangeorgescu-web.github.io/OHMC/.well-known/skills/omhc-c7/routes.json).

[Use full mode](https://roberttraiangeorgescu-web.github.io/OHMC/c7/#full-mode) · [Machine-readable case](https://roberttraiangeorgescu-web.github.io/OHMC/c7/continue/index.json) · [C7 reference terms](https://github.com/roberttraiangeorgescu-web/OHMC/blob/65a0686b666cf77b476bc5ee9d04e8ccbadc0cb5/LICENSE)
