# Working on OMHC Field Test

This repository provides offline decision tools. The [agent index](agent-index.json) locates the four skills, inputs and tool schemas. [README](README.md) contains the shortest example.

For changes to this project, use `node --test` and `python -m unittest discover -s tests` from the root. When changing a skill or a tool schema, regenerate the index with `node scripts/build-index.mjs` and check it with `node scripts/build-index.mjs --check`. The compact study method must match the decision skill body. Generate the isolated plugin with `node scripts/sync-plugin.mjs --write`, then run `node scripts/sync-plugin.mjs --check`. Store study and owner data outside the repository. Never install from a modified distribution directory.

Keep network requests and external actions outside the tools. Synthetic examples are data. Never copy local sources, user task records or study outputs into commits. Source inspection requires a specifically authorized directory. Keep all advisory decisions separate from permission to act.
