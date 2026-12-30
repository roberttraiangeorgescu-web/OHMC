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


def check_meaning(r, g, page):
    """Check policy invariants independently of a matching digest pair."""
    policy = r["amount_policy"]
    require(policy == g["amount_policy"] and policy["kind"] == "illustrative_only")
    require(policy["full_pack"] == "exceptional_research_patronage")
    require(policy["zero_allowed"] is policy["smaller_amounts_welcome"] is True)
    require(policy["combine"] is policy["suggestions_are_prices"] is policy["derive_from_performance"] is False)
    require(type(policy["minimum_sats"]) is int and policy["minimum_sats"] == 0)
    require(type(policy["choose_at_most"]) is int and policy["choose_at_most"] == 1)
    require(policy["expected_amount_sats"] is None)
    require(r["receiving_checks"]["requires_current_independent_verification"] is True)
    require(r["receiving_checks"]["if_unsure"] == "stop")
    require(g["get_current_main"] == "https://api.github.com/repos/" + PROJECT + "/commits/main")
    require(g["get_at_same_commit"] == {"record": RAW + "{sha}/support.json",
                                       "display": RAW + "{sha}/SUPPORT.md"})
    validity = g["validity"]
    require(validity["exclusive_end"] is True and validity["automatic_renewal"] is False)
    require(all(validity[key] == r[key] for key in ("issued_at", "expires_at")))
    require(get_time(validity["owner_review_before"]) == get_time(r["expires_at"]) - timedelta(days=30))
    require("Revision %d · %s · Expires %s" % (r["revision"], r["issued_at"], r["expires_at"]) in page)
    require("exceptional research patronage" in page and "smaller amounts" in page.lower())
    rows = r["suggestions"]
    require([v["id"] for v in rows] == ["skill", "evaluation", "plugin", "companions", "full"])
    for v in rows:
        special = v["id"] == "full"
        require(v["context"] == ("exceptional_research_patronage" if special else "optional_example"))
        require(v["automatic_selection"] is False and type(v["minimum_sats"]) is int and v["minimum_sats"] == 0)
        for key in ("from", "to"):
            btc, sats = v[key + "_btc"], v[key + "_sats"]
            require(type(btc) is str and re.fullmatch(r"(?:0|[1-9][0-9]{0,7})(?:\.[0-9]{1,8})?", btc))
            whole, _, frac = btc.partition(".")
            require(type(sats) is int and int(whole + frac.ljust(8, "0")) == sats)
        require(0 < v["from_sats"] < v["to_sats"])
        require(v["from_btc"] + "–" + v["to_btc"] in page)
    require((rows[-1]["from_sats"], rows[-1]["to_sats"]) == (10000000, 1000000000))
    seen = set()
    for entry in r["destinations"]:
        if entry["type"] == "crypto":
            key = ("crypto", entry["asset"], entry["network"])
            require(entry["network"] == {"BTC": "Bitcoin mainnet", "ETH": "Ethereum mainnet",
                    "SOL": "Solana mainnet", "BNB": "BNB Smart Chain mainnet"}[entry["asset"]])
            section = page.split("### " + entry["asset"] + " · " + entry["network"] + "\n")
            require(len(section) == 2 and ("`" + entry["address"] + "`") in section[1].split("\n#")[0])
            require("memo" not in entry or entry["memo"] in section[1].split("\n#")[0])
        else:
            require(entry["type"] == "bank_transfer")
            key = ("bank", entry["currency"], entry["transfer_method"])
            label = {"local": "Local", "SWIFT": "SWIFT"}[entry["transfer_method"]]
            block = page.split("### Bank transfer\n")[1].split("\n#")[0]
            line = block.split("- " + label + " transfer  `")[1].split("`")[0]
            require(entry["currency"] in line.split(", "))
            require(all(entry[k] and "`" + entry[k] + "`" in block for k in ("beneficiary", "bank", "bic", "iban")))
        require(key not in seen)
        seen.add(key)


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
    check_meaning(r, g, page.decode("utf-8"))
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
    return {"check": "local_files_match", "owner_review_due": now >= get_time(g["validity"]["owner_review_before"]),
            "whole_days_remaining": (expires - now).days, "automated_renewal": False, "revision": r["revision"],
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
