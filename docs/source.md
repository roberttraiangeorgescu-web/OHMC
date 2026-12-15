# How this edition relates to OMHC C7

**Ontodynamic Meta-Hyperstructural Cognition (OMHC)** is a framework originated by Robert Traian Georgescu. Field Test 0.3.2 implements selected, small problems inspired by it. The edition used for source references is `OMHC-COMPLETE-2026-10-09-C7`. The identifiers below let someone who already has the source check the relationship.

| Local component | Where to look in the C7 master | What this edition leaves out |
| --- | --- | --- |
| Recovery | §32.2, line 6171, and U7-I07, line 46873 | The caller supplies dependency edges, evidence and authority. The tool handles one acyclic graph of required inputs. |
| Choice | Discussion of indistinguishable states, line 5497 | Finite supplied scenarios, one shared decision, integer costs and one specific worst-case objective. |
| Coordination | U7-I03, line 46745 | Only two actors, simultaneous binary actions and fixed observations. There is no message protocol. |
| Timing | DOI-I1, line 30732 | A separate arithmetic exercise with known delays on one normalized clock. It assumes the service windows are already established. |
| Comparison | TT.5, line 47272 | Three compact conditions. It omits full-source and implemented-runtime conditions. |

The algorithms, examples and tests here are a separate implementation. A passing test demonstrates a particular behavior under particular inputs. It cannot certify the full framework, establish compliance with a host policy or show that an agent is more capable.

## Optional local collection

The complete pack consists of the integrated C7 master, its native bootstrap, the MAX v2.2.0 overlay and the reconciled V31 Metaatlas. The native bootstrap is the companion for the master. MAX and the atlas are optional references. The four original documents are outside this repository. This project provides no link to download them and conveys no rights over those texts.

The [reader](../skills/omhc-source/scripts/read_source.py) contains exact filenames, byte counts and SHA-256 digests. With permission to process a supplied local directory, run the following from the repository root, replacing FOLDER with that directory.

```sh
python skills/omhc-source/scripts/read_source.py FOLDER verify
python skills/omhc-source/scripts/read_source.py FOLDER find master "Idempotency and retry"
python skills/omhc-source/scripts/read_source.py FOLDER read master 6171 6178
```

`verify` reports each file separately. Missing optional files are reported without failing the core identity check. Any mismatched present file fails verification. Line numbers are one-based and inclusive. A match establishes byte identity only. Renaming, line ending conversion or local edits can cause a mismatch.

The script performs local reads. Anything copied into an agent context may be visible to its model provider or logging system. Use this optional feature only when the processing environment and the intended disclosure are authorized. Do not post source excerpts in issues.

## Reuse

The [MIT license](../LICENSE) covers the independently written Field Test software, examples, documentation, tests and skills provided here. Retain the copyright and license notices in copies or substantial portions. No permission is granted here for the separately held integrated master, native bootstrap, MAX overlay, Metaatlas, embedded materials or third-party marks. A file hash or contribution grants no additional rights.
