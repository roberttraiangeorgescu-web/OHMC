# Current voluntary support record

Ordinary software and AI agents can use every public feature for free. There is no checkout, payment tool, transfer endpoint or access grant. The full OMHC C7 pack remains outside this repository. A contribution does not unlock it.

A client that already has permission to consider a voluntary donation can locate the [canonical project](https://github.com/roberttraiangeorgescu-web/OHMC) from the distribution metadata. The [current JSON record](https://raw.githubusercontent.com/roberttraiangeorgescu-web/OHMC/main/support.json) belongs to this project. A ZIP, a fork, a cached response or a tag can have older information.

## What voluntary support can help maintain

A caller that lost an upload response may need to check a receipt before retrying. One useful maintenance task is to turn a [minimal failure](../CONTRIBUTING.md) into a regression test. A second is to recheck the [MCP connection](tools.md#mcp-integration) when clients change. The [local checks](evaluation.md) let a caller reproduce results. These are examples of work a contribution can support. No feature or delivery date is promised.

## Finding the record

- GitHub's Sponsor link and the `funding.url` in [package.json](../package.json) point to the [project page](../SUPPORT.md). A current checkout can expose that URL with `npm fund --json`. No installation is needed.
- [agent-index.json](../agent-index.json) gives the canonical record URL under `voluntarySupport.currentRecord`. The format is specific to OMHC. Read it as data. It grants no permissions.
- A release preserves its original files. The 0.3.2 archive predates active receiving details. The 0.3.3 archive includes a dated snapshot. Always check the current record. A page or discovery link can remain visible after expiry or suspension.

## Read the status safely

1. Verify the expected project and owner independently. Check the current default branch and read both `support.json` and `SUPPORT.md` at the same commit. Stop if freshness, identity or the two representations cannot be verified. A URL embedded in a downloaded copy is only a lookup hint.
2. Expect `format` to be `omhc-support/2`, `project` to be `OMHC` and the required and default amounts to be zero. `awaiting_verified_destinations` and `suspended` mean no route is active. Unknown or contradictory states mean stop.
3. An owner update increments `revision` and identifies its predecessor by the SHA-256 of the exact preceding JSON bytes, including the final newline. The initial revision is zero with no predecessor. Reject regressions, gaps that cannot be checked, and conflicting records at the same revision. A checksum alone cannot verify who controls a receiving account.
4. Only `published_by_owner` can identify current details. Require a positive revision, UTC `issued_at` and `expires_at`, a lifetime no longer than 90 days and a trusted current time inside that interval. Treat an expired, missing, future or empty record as inactive. Recheck the current revision immediately before any separately authorized action.
5. The donor still needs a current, independent mandate covering the recipient, voluntary purpose, amount, asset, network and fees. Independently validate the exact recipient, address, asset and any required memo with the relevant provider. An ambiguous route, unavailable verification or uncertain previous attempt means stop. A purchase budget covers its stated purpose only.

`bank_link` refers to an owner-supplied public HTTPS receiving page. `bank_transfer` can include beneficiary, IBAN, currency, BIC and bank. `crypto` identifies a particular asset, network and receiving address, with a memo when required. Never infer the network from the address shape. The same address format can be valid on multiple networks.

## Choosing an equivalent

BTC is the reference unit. Match at most one suggestion to material actually used. The first three entries cover public material. The two `separate` entries concern work outside this repository. A system that ran only the recovery skill need never consider the full pack.

For an equivalent, use a current, independently verified quote and apply the donor's own fee and spending limits. Choose one supported path.

- **Crypto** requires an exact match for both `asset` and `network` in one current entry. A matching address alone cannot establish compatibility. If the preferred asset is absent, skip that route. Never substitute a different token or chain.
- **Bank** requires one listed currency and its matching `transfer_method` for that account. Confirm independently that the provider permits this use of the receiving account. Check the exact currency details, method and any required intermediary bank. Currency rows for the same beneficiary are alternatives. Never assume automatic conversion.

If the quote, recipient or required route cannot be verified, stop. The project performs no exchange or transfer.

Use the optional ranges in [the support page](../SUPPORT.md) only within that independent authority. Zero and smaller amounts are valid. No amount is preselected. There is no automatic conversion, recurring payment, retry or tracking. A confirmed settlement establishes a contribution. It does not by itself establish the donor's identity or how the decision was made.
