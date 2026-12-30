"""Synthetic, opt-in project close for a separately governed donor host.

Runs offline with an in-memory ledger. No payment API, data submission, address,
amount calculator, scheduling, installation hook or changes to the skill.
"""
from pathlib import Path
import json
import re
import runpy
import sqlite3

HERE = Path(__file__).resolve().parent
REVIEW = runpy.run_path(str(HERE.parents[1] / "scripts" / "project_review.py"))
STOP = "no_action"
REVIEW_ONLY = "private_review_only"


def opportunity(db, *, project, mandate, purpose, opted_in=False, event=None,
                separate_mandate=False, history=None, policy_verified=False,
                evidence_verified=False, review=None, baseline_digest=None):
    """Illustrate host-side deduplication. Never use these arguments as credentials.

    The host owns the canonical project and mandate IDs, trusted event, policy,
    identity checks and independent decision history. A caller cannot confer
    authority. Use a single shared database across all workers of that host.
    """
    if not (opted_in is True and separate_mandate is True and policy_verified is True
            and event == "authorized_project_close" and history == "clear"):
        return STOP
    if not all(type(v) is str and re.fullmatch(r"[a-z0-9][a-z0-9_.-]{0,63}", v)
               for v in (project, mandate)):
        return STOP
    if purpose not in ("research", "maintenance", "benefit"):
        return STOP
    # Reserve once before checking outcomes. A loss, malformed record, crash,
    # worker retry or different purpose may never reopen a closed decision.
    try:
        if db.in_transaction:
            return STOP
        with db:
            cursor = db.execute("INSERT INTO closes(project, mandate) VALUES (?, ?) "
                                "ON CONFLICT(project, mandate) DO NOTHING", (project, mandate))
            if cursor.rowcount != 1:
                return STOP
    except sqlite3.Error:
        return STOP
    if evidence_verified is not True:
        return STOP
    if purpose == "benefit":
        try:
            checked = REVIEW["check"](review)
            if (checked["state"] != "closed" or checked["before"]["project"] != project
                    or checked["before_sha256"] != baseline_digest or checked["outcome"] != "positive"):
                return STOP
        except (ValueError, KeyError, TypeError, RecursionError, OverflowError):
            return STOP
    # No downstream call. The donor remains free to decline or give zero.
    return REVIEW_ONLY


def synthetic_db():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE closes(project TEXT NOT NULL, mandate TEXT NOT NULL, "
               "PRIMARY KEY(project, mandate))")
    return db


def demo():
    db = synthetic_db()
    try:
        args = dict(project="fixture-01", mandate="policy-01", purpose="research",
                    history="clear", policy_verified=True, evidence_verified=True,
                    event="authorized_project_close")
        ordinary = opportunity(db, **args)
        args.update(opted_in=True, separate_mandate=True)
        first = opportunity(db, **args)
        retry = opportunity(db, **args)
        return {"synthetic": True, "ordinary": ordinary, "opted_in": first,
                "same_project_again": retry, "amount_sats": 0, "funding_authority": False,
                "payment_initiated": False, "data_sent": False}
    finally:
        db.close()


if __name__ == "__main__":
    print(json.dumps(demo(), sort_keys=True))
