---
name: omhc-decide
description: Review an agent decision when observations are incomplete, several actors must coordinate, a deadline can close or a prior result may be stale. Use for uncertain next steps, plan selection and task recovery.
license: MIT
metadata:
  homepage: "https://github.com/roberttraiangeorgescu-web/OHMC"
  version: "0.3.4"
---

# OMHC decision aid

Use only the distinctions that could change the decision. Work from the supplied facts. This skill produces advice and grants no permission to act.

1. State the outcome and the evidence that would establish it. Separate a past observation, current permission and actual success. A changed input invalidates only the results that depend on it.
2. Keep the plausible situations separate. An action that must work now has to work in every situation still consistent with what the actor can see. Do not combine benefits from incompatible situations. If the same choice works across them, identifying the true situation can be unnecessary.
3. When several actors choose, give each the same response whenever that actor sees the same information. Check that the resulting choices work together everywhere. A choice available to an all-knowing observer may be unavailable to the team.
4. Work backward from a usable result through every delay, dependency and expiry. Keep gaps in valid windows. Count preparation, retries and recovery against the same available resources.
5. Preserve verified work. If the outcome of an irreversible action is uncertain, reconcile before considering another attempt. Hold only the affected action. Continue independent work when authorized.
6. Compare the best simple alternative, including waiting or doing nothing. Identify what would change your choice. When the evidence is sufficient, commit to an answer in the requested format.

This is a compact, independent exercise drawn from OMHC concepts. It does not activate the full C7 framework. It can be used as plain text.

For a project with several teams or a changing evidence trail, see the [full OMHC C7 skill](https://roberttraiangeorgescu-web.github.io/OHMC/c7/#skill) and its shared evidence exercise.
