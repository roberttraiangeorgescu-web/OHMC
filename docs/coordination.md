# A task both agents can solve only if they share information

Two workers must choose a route, 0 or 1. Each sees only a local congestion flag. They have to agree when at least one route is clear. When both flags are raised, they must separate. They can agree on rules in advance. Once the flags arrive there is no communication.

| First flag | Second flag | Allowed pair of routes |
| ---: | ---: | --- |
| 0 | 0 | 00 or 11 |
| 0 | 1 | 00 or 11 |
| 1 | 0 | 00 or 11 |
| 1 | 1 | 01 or 10 |

Every row has a solution. Can the two workers execute one plan that works in every row?

## Try the test

From the repository root in a POSIX shell, run

```sh
node omhc.mjs coordinate < examples/conflict.json
```

With PowerShell, use `Get-Content -Raw examples/conflict.json | node omhc.mjs coordinate`.

```json
{"advisoryOnly":true,"status":"no_local_policy","policy":null,"conflict":["00","01","10","11"]}
```

## Why all four rows matter

Call the first worker's two possible answers A0 and A1. Call the second worker's answers B0 and B1.

1. The first row forces A0 and B0 to be equal.
2. The second row forces A0 and B1 to be equal.
3. The third row forces A1 and B0 to be equal.

All four answers must now be equal. The final row requires A1 and B1 to differ. Removing any one row makes the remaining rules consistent.

A coordinator with both flags could simply choose 00 except on the last row, where it could choose 01. The workers lack that information. One possible repair, **if communication is permitted**, is to send the first flag to the second worker. The first then chooses 0. The second chooses 1 exactly when both flags are raised. In a real system, account for the delay and the chance the message is lost.

Try the [feasible case](../examples/coordinate.json) to see how a policy is returned. The [tool contract](tools.md#coordinate) explains why this conclusion is limited to the specified two-actor model.
