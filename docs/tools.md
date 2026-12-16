# Local tool reference

Run `node omhc.mjs tools` to read the four tool descriptions and JSON input schemas. Run `node omhc.mjs demo` to try the included records. Node.js 20+ is sufficient. There are no package dependencies. Do not send private text, credentials, bank records or raw event logs. Convert the facts to short identifiers locally.

The CLI accepts one UTF-8 JSON object on stdin. The command name is the tool name without `omhc_`. A successful result is JSON on stdout and has `advisoryOnly: true`. An input failure writes a JSON error to stderr and exits with code 2. A local operational failure exits with code 1. The size limit is 2 MiB per object, or per line in MCP mode. Use unique JSON keys and plain integer literals. Duplicate keys and non-integer numeric spellings in tool inputs are rejected during decoding, before the tools can use a rounded value. Numeric client metadata can still contain decimals. JSON nesting is limited to 128 containers.

An identifier contains 1–64 ASCII letters, digits, underscores, dots or hyphens and starts with a letter or digit. All numbers are nonnegative safe integers up to 9,007,199,254,740,991. Keys outside the declared input records are rejected. Set a common unit and clock before calling a tool. All conclusions depend on the input. No tool checks the real world, authorizes work or sends a request.

## Resume

[Sample data](../examples/resume.json) · `node omhc.mjs resume` · `omhc_resume`

Supply `jobs`, a nonempty list of up to 128 records. Each has a unique `id`, a list of distinct prerequisite IDs in `requires`, a `state` and an `effect` of `local` or `external`. The graph must be acyclic. Use `external` for operations with consequences outside the local calculation or any nontrivial side effect. Optional `authorized` must be a boolean and defaults to false. It means the caller has independently established permission for local recomputation.

| State | Meaning |
| --- | --- |
| `verified` | There is evidence for the result on its recorded inputs. |
| `changed` | The old result is known to be stale. |
| `missing` | No current result exists and there is no unresolved attempt. |
| `uncertain` | An attempted action or result still needs reconciliation. |

Results have a `plan` sorted by ID. Each row gives the ID, its decision and `waitsFor`, the direct prerequisites that are not currently usable. The list is advisory, never an execution order.

| Decision | Interpretation |
| --- | --- |
| `reconcile` | First establish what happened. This stays visible even if a prerequisite also changed. |
| `wait` | At least one prerequisite is unusable. |
| `keep` | The reported result and all prerequisites are still usable. |
| `review_external` | A new external action requires a separate decision and current authority. |
| `recompute_local` | A missing or changed local result has usable inputs and reported permission. |
| `check_permission` | Permission for local work is absent. |

Before calling the tool again, carry forward both sorted lists. They contain only previously verified jobs and never overlap.

- `invalidate` lists results that depend on a known change. Treat them as changed until you verify that they still apply or replace them.
- `recheck` lists results waiting on a missing or uncertain input with no known change. Compare the recovered input to the version the result actually used. Mark a confirmed mismatch as changed and an unresolved match as uncertain. Keep a verified state only for a confirmed match. A new copy with the same filename is insufficient.

For example, a verified summary based on a missing table waits and appears in `recheck`. If you recover the same table, the summary can be kept. If you rebuild the table with new values, the old summary needs review. The planner is stateless and cannot perform the comparison on your behalf.

Record completed external operations separately, even if a new revision is needed. A stale delivery does not justify replaying a previous upload. For an uncertain attempt preserve its identity and check its outcome before reclassifying it. `allVerified` is true exactly when every row is `keep`. It only summarizes the supplied graph.

## Choose

[Sample data](../examples/choose.json) · `node omhc.mjs choose` · `omhc_choose`

Supply 1–64 distinct `options` and 1–64 `worlds` with unique IDs. Each world has an `id` and a list of `costs` in the same order as the options. Use `null` for unavailable or unsupported combinations. Zero is a valid cost. Optional `budget` is a hard inclusive cap in every world. Without a cap, any supplied valid cost qualifies.

The decision is made **before** the world becomes known. First remove every option excluded in at least one world. Among the survivors minimize the maximum cost. Return all tied names in input order as `best`, the value as `worstCost`, and the exclusions for each option in `analysis`.

- `common_option` means at least one common option exists.
- `uncovered_world` identifies worlds in `uncovered` where no option works.
- `no_common_option` means each world has some feasible option but a single choice cannot cover them all.

For both failure states, `best` is empty and `worstCost` is null. Unknown facts are treated conservatively. Probabilities, switching after observation and risk preferences are outside this model.

## Coordinate

[Feasible input](../examples/coordinate.json) · [Conflict](../examples/conflict.json) · `node omhc.mjs coordinate` · `omhc_coordinate`

Supply 1–64 `cases`. Each has a unique `id`, two signal IDs in `observed` and a list of distinct allowed output pairs in `allowed`. Each pair is a string from `00`, `01`, `10` and `11`. An empty list means no output is allowed. The actors choose simultaneous binary outputs using only their own signal. The same signal always implies the same output for that actor. Signal names are private to each actor.

Each forbidden pair yields two logical implications. A 2-SAT check detects contradictory requirements. When a policy exists, `policy_found` returns the lexicographically first `policy` in actor order and sorted signal order, preferring 0. With `no_local_policy`, `policy` is null and `conflict` lists a subset that remains impossible. Removing any single listed case restores feasibility within that subset. Other conflicts may exist and the returned one need not have the fewest cases. See the [worked example](coordination.md).

## Window

[Sample data](../examples/window.json) · `node omhc.mjs window` · `omhc_window`

Supply 1–64 `modes` with unique IDs. Each mode needs an `id`, nonnegative `delay`, positive `duration` and up to 64 closed service `windows` of the form `[start,end]`. Times are integers on one normalized clock. The delay follows launch immediately. Service begins at the end of the delay and must fit, including its endpoint, inside one listed window. Waiting, splitting service and joining overlapping windows to make one longer service window are excluded.

For a service window [a,b], candidate launch times range from max(0, a − delay) to b − duration − delay. Drop empty ranges. Combine valid launch ranges in each mode, then intersect those sets across all modes. The result gives `byMode`, the common `feasible` intervals, `earliest` and `latest`. Empty intersections produce `no_common_start` with null bounds. Otherwise the status is `feasible`. In the demo, times 3–5 and 11–12 work. Time 8 does not.

## MCP integration

Use `node /absolute/path/to/omhc.mjs mcp` as a local [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio) process. Send one JSON-RPC message per line. Both protocol generations support `tools/list` and `tools/call`. No HTTP endpoint is required.

- **2026-07-28** supports [discovery](https://modelcontextprotocol.io/specification/2026-07-28/server/discover) and per-request metadata. Include the protocol version and client capabilities in each request. Completed results identify the server in `_meta`. Discovery and tool listings return [cache hints](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching) with `ttlMs` set to zero and `cacheScope` set to `private`. Tool decisions carry no cache hints.
- **Earlier clients** can use the [initialization handshake](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle) and `ping`. The [2026-07-28 revision](https://modelcontextprotocol.io/specification/2026-07-28/changelog) removed both methods.

For a current client, this one-line request lists all four tools.

```json
{"jsonrpc":"2.0","id":"list","method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
```

Successful calls return a text JSON representation and matching structured data. Decision inputs that fail the tool contract are tool errors. In a valid JSON request, ambiguous argument keys or numeric spellings return a parameter error with the original ID. An ambiguous request ID cannot be echoed. Unknown methods and names produce protocol errors. The local server cannot read C7 sources or run the evaluation scripts. Those are separate, explicitly invoked Python programs.

## Reproduce the bundle

An MCPB file is a ZIP package for a compatible client. This one runs a local Node.js 20+ process over standard input and output. It includes a manifest, a short guide, the license, three JavaScript source files and four synthetic examples. The package is unsigned. A hash from the same source checks consistency only.

From a trusted checkout of version 0.3.3 with LF line endings and Python 3.10 or later, choose an existing directory outside the checkout. For example, with the parent directory as the destination, run

```sh
python scripts/build-bundle.py --out ..
python -m unittest discover -s tests -p test_bundle.py
```

Compare the printed SHA-256 with the `fileSha256` in a separately trusted [server descriptor](../server.json) for this exact version. Verify the downloaded bytes too. Use `Get-FileHash -Algorithm SHA256` on Windows or `sha256sum` on Linux. Stop if anything differs. The builder refuses to replace a different file.

The manifest describes what a compatible client may launch after approval. The descriptor identifies the artifact. Its presence does not establish a registry listing. You can also use the [direct stdio setup](#mcp-integration) without installing a bundle.
