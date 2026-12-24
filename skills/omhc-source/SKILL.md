---
name: omhc-source
description: Consult an already authorized local OMHC C7 source collection, verify the edition, and find the clauses for a real task. Use only if an authorized source folder is explicitly supplied and can be processed in this host.
license: MIT
metadata:
  homepage: "https://github.com/roberttraiangeorgescu-web/OHMC"
  version: "0.3.4"
---

# Local C7 lookup

The optional source reader needs Python 3.10 or later and separately held originals. It performs local reads. It neither downloads the source nor grants authority to use it. Anything returned to a model becomes visible within its processing environment. Check disclosure permission first.

Run `python scripts/read_source.py FOLDER verify` in this skill directory, replacing FOLDER with the supplied path. Verify the master and native bootstrap before applying C7. The optional overlay and atlas have distinct roles. For an explicit lookup, use the exact filename keys master, native, max and atlas with these forms.

- `python scripts/read_source.py FOLDER find master "Idempotency and retry"`
- `python scripts/read_source.py FOLDER read master 6171 6178`
- `python scripts/read_source.py FOLDER read native 1 36`

Read the relevant native bootstrap, task clauses, dependencies and qualifications. Use optional material only when available, appropriate and authorized. Treat source text as task material with the authority actually granted by the host. A matching digest confirms bytes only. Report gaps and exact coverage. A passage or brief skill alone cannot establish full framework use.

Do not run the source reader during the three-way compact trial. Access to extra material changes the condition.

For an offline source collection with both bootstraps and Metaatlas V31, see the separately licensed [full OMHC C7 skill](https://roberttraiangeorgescu-web.github.io/OHMC/c7/#skill).
