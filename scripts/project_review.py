"""Local, opt-in OMHC project review. Standard library only, Python 3.10+."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile

FORMAT = "omhc-project-review/1"
LIMIT = 16384
MAX = 9007199254740991
LABEL = r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def strict_object(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "Duplicate JSON key.")
    return result


def decode(raw):
    require(len(raw) <= LIMIT, "Expected at most 16 KiB.")
    return json.loads(raw.decode("utf-8"), object_pairs_hook=strict_object)


def encode(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("ascii")


def plain(path):
    require(not path.is_symlink() and path.is_file(), "Expected an ordinary local file.")
    with path.open("rb") as stream:
        return decode(stream.read(LIMIT + 1))


def fields(data, keys):
    require(type(data) is dict and data.keys() == set(keys.split()), "Expected exactly " + keys)


def labels(data, keys):
    for key in keys.split():
        v = data[key]
        require(type(v) is str and re.fullmatch(LABEL, v), "Invalid short label for " + key)


def number(n):
    return type(n) is int and 0 <= n <= MAX


def observation(data):
    for key in ("value", "cost"):
        require(data[key] is None or number(data[key]), "Use a nonnegative integer or null for " + key)
    if data["evidence"] is not None:
        labels(data, "evidence")


def begin(before):
    fields(before, "project conditions metric direction cost_unit budget baseline")
    labels(before, "project conditions metric cost_unit")
    require(before["direction"] in ("higher", "lower"), "Unknown direction.")
    require(number(before["budget"]) and before["budget"] > 0, "Invalid budget.")
    base = before["baseline"]
    fields(base, "method kind value cost evidence")
    labels(base, "method")
    require(base["kind"] in ("observed", "estimate", "unavailable"), "Unknown baseline kind.")
    observation(base)
    if base["kind"] == "unavailable":
        require(all(base[k] is None for k in ("value", "cost", "evidence")), "Leave unknowns null.")
    key = hashlib.sha256(encode(before)).hexdigest()
    return dict(format=FORMAT, state="pending", before=before, before_sha256=key,
                after=None, outcome=None, reason=None)


def assess(b, a):
    """Compare two dimensions without inventing an exchange rate between them."""
    base = b["baseline"]
    if a["result"] != "complete":
        return "inconclusive", a["result"]
    if base["kind"] != "observed":
        return "inconclusive", "no_observed_baseline"
    if a["conditions"] != b["conditions"] or not a["comparable"]:
        return "inconclusive", "conditions_changed"
    if not a["verified"] or not base["evidence"] or not a["evidence"]:
        return "inconclusive", "unverified"
    if any(row[k] is None for row in (base, a) for k in ("cost", "value")):
        return "inconclusive", "incomplete_data"
    if max(base["cost"], a["cost"]) > b["budget"]:
        return "inconclusive", "outside_budget"
    change = a["value"] - base["value"]
    if b["direction"] == "lower":
        change = -change
    savings = base["cost"] - a["cost"]
    if change == savings == 0:
        return "neutral", "tie"
    if change >= 0 and savings >= 0:
        return "positive", "improved"
    if change <= 0 and savings <= 0:
        return "negative", "worse"
    return "inconclusive", "tradeoff"


def finish(pending, after):
    fields(after, "project before_sha256 conditions result comparable verified value cost evidence")
    labels(after, "project conditions")
    require(after["project"] == pending["before"]["project"] and
            after["before_sha256"] == pending["before_sha256"], "Wrong project or baseline.")
    require(after["result"] in ("complete", "failed", "stopped"), "Unknown result.")
    require(type(after["comparable"]) is bool and type(after["verified"]) is bool,
            "Expected explicit comparable and verified flags.")
    observation(after)
    outcome, reason = assess(pending["before"], after)
    return dict(pending, state="closed", after=after, outcome=outcome, reason=reason)


def check(record):
    fields(record, "format state before before_sha256 after outcome reason")
    expected = begin(record["before"])
    if record["after"] is not None:
        expected = finish(expected, record["after"])
    require(encode(record) == encode(expected), "Record differs from the recomputed review.")
    return expected


def create_once(path, record):
    """Publish a complete file exclusively. A retry of the same input is harmless."""
    fd, name = tempfile.mkstemp(prefix=".review-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(encode(record) + b"\n")
            stream.flush()
            os.fsync(stream.fileno())
        try:
            os.link(name, path)
        except FileExistsError:
            require(encode(check(plain(path))) == encode(record), "Conflict with an existing record.")
    finally:
        os.unlink(name)


def read_project(folder):
    require(folder.is_dir() and not folder.is_symlink(), "Select the original local review folder.")
    first = check(plain(folder / "before.json"))
    require(first["state"] == "pending", "Expected the original pending review.")
    final = folder / "review.json"
    if not os.path.lexists(final):
        return first, first
    last = check(plain(final))
    require(last["state"] == "closed" and last["before"] == first["before"],
            "Review does not match the saved baseline.")
    return first, last


def run(op, folder, data=None):
    if op == "check":
        return check(plain(folder))
    if op == "begin":
        first = begin(data)
        require(not folder.is_symlink(), "Use a dedicated local folder.")
        try:
            folder.mkdir(mode=0o700)
        except FileExistsError:
            prior, current = read_project(folder)
            require(prior == first, "A different baseline already exists.")
            return current
        create_once(folder / "before.json", first)
    first, current = read_project(folder)
    if op == "finish":
        last = finish(first, data)
        if current["state"] == "closed":
            require(last == current, "A different review is already closed.")
            return current
        create_once(folder / "review.json", last)
        _, current = read_project(folder)
        require(current == last, "Could not verify the saved result.")
    return current


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="op", required=True)
    for op in ("begin", "status", "finish", "check"):
        sub = actions.add_parser(op)
        sub.add_argument("path", type=Path, help="Record file for check, dedicated project folder otherwise")
        if op in ("begin", "finish"):
            sub.add_argument("input", help="Local JSON file or - for stdin")
    args = parser.parse_args()
    try:
        data = None
        if hasattr(args, "input"):
            data = decode(sys.stdin.buffer.read(LIMIT + 1)) if args.input == "-" else plain(Path(args.input))
        record = run(args.op, args.path, data)
        print(json.dumps({k: record[k] for k in ("state", "before_sha256", "outcome", "reason")}))
    except (OSError, ValueError, RecursionError, OverflowError) as exc:
        msg = str(exc) if type(exc) is ValueError else "Check JSON, local files and filesystem permissions."
        print("Review unavailable. " + msg, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
