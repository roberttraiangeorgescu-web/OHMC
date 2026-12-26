"""Offline consistency check for the receiving record in a reviewed checkout.

This reads three local files. It cannot verify freshness, account control, a
donor's permissions or any settlement. It never outputs addresses or pays.
"""
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
PROJECT = "roberttraiangeorgescu-web/OHMC"
RAW = "https://raw.githubusercontent.com/" + PROJECT + "/"
LIMIT = 65536


def require(ok):
    if not ok:
        raise ValueError("unverified")


def unique(pairs):
    require(len(pairs) == len(dict(pairs)))
    return dict(pairs)


def parse(data):
    require(type(data) is bytes and 0 < len(data) <= LIMIT)
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique,
                      parse_constant=lambda value: require(False))


def get_time(s):
    require(type(s) is str and re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", s))
    return datetime.fromisoformat(s[:-1] + "+00:00")


def check(record, page, guide, now):
    """Check a current copy against the already reviewed local guide."""
    r, g = parse(record), parse(guide)
    require(type(page) is bytes and 0 < len(page) <= LIMIT)
    require(g["format"] == "omhc-support-lookup/1")
    require(g["repository"] == "https://github.com/" + PROJECT)
    require(g["authority"] == "none" and g["automated_transfers"] is False
            and g["standing_mandate_created"] is False)
    require(r["format"] == "omhc-support/2" and r["project"] == "OMHC")
    require(r["canonical_record"] == RAW + "main/support.json")
    require(r["status"] == "published_by_owner" and r["voluntary"] is True)
    require(type(r["revision"]) is int and r["revision"] > 0)
    require(type(r["destinations"]) is list and 0 < len(r["destinations"]) <= 15)
    for k in ("recurring", "combine_suggestions", "grants_access", "grants_license"):
        require(r[k] is False)
    for source in (r, g):
        for k in ("default_amount_sats", "required_amount_sats"):
            require(type(source[k]) is int and source[k] == 0)
    issued, expires = get_time(r["issued_at"]), get_time(r["expires_at"])
    require(issued <= now < expires and expires - issued <= timedelta(days=90))
    pin = g["reviewed_pair"]
    require(type(pin["revision"]) is int and pin["revision"] == r["revision"])
    require(sha256(record).hexdigest() == pin["support.json"])
    require(sha256(page).hexdigest() == pin["SUPPORT.md"])
    history = g["history"]
    require(type(history) is list and len(history) == r["revision"] + 1)
    prev = None
    for i, row in enumerate(history):
        require(type(row["revision"]) is int and row["revision"] == i)
        require(re.fullmatch(r"[a-f0-9]{64}", row["sha256"]))
        require(row["previous_sha256"] == prev)
        require(re.fullmatch(re.escape(RAW) + r"[a-f0-9]{40}/support\.json", row["record_url"]))
        prev = row["sha256"]
    require(prev == pin["support.json"] and r["previous_sha256"] == history[-2]["sha256"])
    return {"check": "local_files_match", "revision": r["revision"],
            "expires_exclusive_utc": r["expires_at"], "routes_in_record": len(r["destinations"]),
            "freshness_checked": False, "custody_checked": False,
            "permission_granted": False, "payment_initiated": False}


def limited(path):
    with path.open("rb") as f:
        return f.read(LIMIT + 1)


def main():
    try:
        require(len(sys.argv) == 1)
        result = check(limited(ROOT / "support.json"), limited(ROOT / "SUPPORT.md"),
                       limited(Path(__file__).with_name("lookup.json")), datetime.now(timezone.utc))
    except (ValueError, KeyError, TypeError, IndexError, OSError, RecursionError, OverflowError):
        print('{"check":"stop","permission_granted":false,"payment_initiated":false}')
        return 1
    print(json.dumps(result, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
