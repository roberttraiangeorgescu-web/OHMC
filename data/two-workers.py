"""Reproduce the two-worker example with Python 3.10+ and no dependencies.

The route choices are abstract bits. This script has no network operations.
It reads no files. The trial enumerates rule tables and writes JSON to stdout.
"""
from itertools import product
import json

BITS = (0, 1)
FLAGS = tuple(product(BITS, repeat=2))


def allowed(x, y, a, b):
    # Choose the same route except when both flags are raised.
    return (a != b) == bool(x and y)


def evaluate(channel):
    """Choose one deterministic pair of local rules before the flags arrive."""
    if channel == "no_message":
        outcomes = [(x, y, None) for x, y in FLAGS]
    elif channel == "delivered":
        outcomes = [(x, y, x) for x, y in FLAGS]
    elif channel == "may_drop":
        outcomes = [(x, y, m) for x, y in FLAGS for m in (x, None)]
    else:
        raise ValueError(channel)

    # A sees x. B sees y and a copy of x, or a detectable absence.
    b_views = list(dict.fromkeys((y, m) for x, y, m in outcomes))
    hist = {}
    witness = None
    best = -1
    for A in product(BITS, repeat=2):
        for choices in product(BITS, repeat=len(b_views)):
            B = dict(zip(b_views, choices))
            score = sum(allowed(x, y, A[x], B[y, m]) for x, y, m in outcomes)
            hist[score] = hist.get(score, 0) + 1
            if score > best:
                best = score
                witness = {"a": list(A), "b": [
                    {"local": y, "message": m, "output": B[y, m]} for y, m in b_views
                ]}
    return {"scenario": channel, "rows": len(outcomes), "policies": sum(hist.values()),
            "best_correct": best, "all_rows_satisfied": best == len(outcomes),
            "histogram": {str(n): hist[n] for n in sorted(hist)}, "witness": witness}


def main():
    rows = [evaluate(name) for name in ("no_message", "delivered", "may_drop")]
    if [(r["best_correct"], r["rows"], r["policies"]) for r in rows] != [
            (3, 4, 16), (4, 4, 64), (7, 8, 256)]:
        raise RuntimeError("Unexpected enumeration result")
    print(json.dumps({"format": "omhc-two-workers/1",
                      "scope": "Exact counts for these finite tables. No throughput, probabilities or model performance.",
                      "scenarios": rows}, indent=2))


if __name__ == "__main__":
    main()
