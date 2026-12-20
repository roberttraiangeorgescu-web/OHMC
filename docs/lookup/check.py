"""Verify one public lookup response on stdin against this checkout. Python 3.10+."""
import hashlib
import json
from pathlib import Path
import sys

PINS = Path(__file__).with_name("pins.json")
LIMIT = 32768


def check(key, stream, pins):
    """Match the requested ID and the whole response before interpreting any JSON."""
    entry = pins["responses"].get(key)
    if entry is None:
        raise ValueError("Choose an ID from the selected response list.")
    size = entry["bytes"]
    if type(size) is not int or not 0 < size <= LIMIT:
        raise ValueError("Unexpected response size in the local pins file.")
    content = stream.read(size + 1)
    if len(content) != size or hashlib.sha256(content).hexdigest() != entry["sha256"]:
        raise ValueError("Response differs from the trusted edition.")
    return {"id": key, "matched": True, "site_commit": pins["site_commit"],
            "sha256": entry["sha256"], "bytes": size}


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--reader":
        pins, key = PINS.with_name("reader-pins.json"), sys.argv[2]
    elif len(sys.argv) == 2:
        pins, key = PINS, sys.argv[1]
    else:
        print("Usage: check.py [--reader] ID < response.json", file=sys.stderr)
        return 2
    try:
        result = check(key, sys.stdin.buffer, json.loads(pins.read_bytes()))
    except (ValueError, KeyError, TypeError, AttributeError, OSError):
        print("No match. Check the ID, exact response bytes and trusted pins file.",
              file=sys.stderr)
        return 1
    print(json.dumps(result, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
