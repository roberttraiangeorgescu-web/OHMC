"""Replay a failed local worker using disposable SQLite stores and Field Test 0.3.3.
Run from a writable repository copy with Python 3.10+ and Node.js 20+. All effects are
synthetic rows. No upload, network, external service, account or model is used.
"""

import hashlib
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from contextlib import closing
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIGEST = "be2cbf105f907f83495c48046bae7f18ace51fcacf9adb7354c064de538285e8"
PHASES = ("before", "after")
READS = ("current", "unavailable", "old-version")
# (name, check before retry, unique operation key, use Field Test)
POLICIES = [
    ("repeat", False, False, False),
    ("repeat-key", False, True, False),
    ("rule", True, False, False),
    ("field", True, False, True),
    ("rule-key", True, True, False),
    ("field-key", True, True, True),
]
WORKER = """
import sys, os, sqlite3
db=sqlite3.connect('receiver.db')
db.execute('pragma synchronous=FULL')
db.execute('begin immediate')
db.execute("insert into effects values ('req-02','report','v2')")
if sys.argv[1]=='after':
    db.commit()
os._exit(47)
"""
JS = """
import {resume} from '../core/decisions.mjs'
let outputs={}
for(const state of ['missing','verified','uncertain']){
 const input={jobs:[
  {id:'announce',requires:['deliver'],effect:'external',state:'missing'},
  {id:'deliver',requires:['body'],effect:'external',state},
  {id:'independent',requires:[],effect:'local',state:'verified'},
  {id:'body',requires:[],effect:'local',state:'verified'}]}
 outputs[state]=resume(input)
}
console.log(JSON.stringify(outputs))
"""
COUNT = "select count(*) from effects where op='req-02' and document='report' and revision='v2'"
SEED = "select count(*) from effects where op='req-01' and document='report' and revision='v1'"


def check(value, why):
    if not value:
        raise ValueError(why)


def digest(b):
    return hashlib.sha256(b).hexdigest()


def planner():
    module = HERE.parent / "core/decisions.mjs"
    check(digest(module.read_bytes()) == DIGEST, "Unexpected software version")
    node = shutil.which("node")
    check(node, "Node.js is required")
    env = {
        k: v
        for k, v in os.environ.items()
        if k.upper()
        in (
            "SYSTEMROOT",
            "WINDIR",
            "SYSTEMDRIVE",
            "COMSPEC",
            "PATHEXT",
            "PATH",
            "TEMP",
            "TMP",
            "TMPDIR",
            "OS",
        )
    }
    result = subprocess.run(
        [node, "--input-type=module", "-e", JS],
        cwd=HERE,
        env=env,
        stdin=subprocess.DEVNULL,
        timeout=25,
        capture_output=True,
        check=True,
    )
    records = json.loads(result.stdout)
    check(set(records) == {"missing", "uncertain", "verified"}, "Incomplete advice")
    actions = {}
    for state, pack in records.items():
        plan = {j["id"]: j["decision"] for j in pack["plan"]}
        check(
            pack["advisoryOnly"] is True and plan["independent"] == plan["body"] == "keep",
            "Lost independent result",
        )
        check(
            plan["announce"] == ("review_external" if state == "verified" else "wait"),
            "Incorrect dependent advice",
        )
        actions[state] = plan["deliver"]
    check(digest(module.read_bytes()) == DIGEST, "Software changed during the test")
    return actions


def counts(path):
    with closing(sqlite3.connect(path)) as db:
        observed = db.execute(COUNT).fetchone()[0]
        check(db.execute(SEED).fetchone()[0] == 1, "Older version lost or repeated")
        check(
            db.execute("select count(*) from effects").fetchone()[0] == 1 + observed,
            "Extra record",
        )
        check(db.execute("pragma integrity_check").fetchall() == [("ok",)], "Receiver integrity")
        return observed


def fixture(folder, phase, keyed):
    folder.mkdir()
    path = folder / "receiver.db"
    with closing(sqlite3.connect(path)) as db:
        unique = "unique" if keyed else ""
        db.execute(
            "create table effects(op text not null "
            + unique
            + ", document text not null, revision text not null)"
        )
        db.execute("insert into effects values ('req-01','report','v1')")
        db.commit()
    job = subprocess.run(
        [sys.executable, "-I", "-B", "-c", WORKER, phase],
        cwd=folder,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        timeout=25,
    )
    check(job.returncode == 47 and not job.stdout and not job.stderr, "Unexpected child response")
    present = counts(path)
    check(present == int(phase == "after"), "Unexpected commit outcome")
    # Read a consistent recovered snapshot, including any completed rollback.
    snapshot = folder / "clean.db"
    with closing(sqlite3.connect(path)) as source, closing(sqlite3.connect(snapshot)) as dest:
        source.backup(dest)
    check(counts(snapshot) == present, "Backup mismatch")
    return snapshot


def inspect(db, mode):
    if mode == "unavailable":
        return "uncertain"
    if mode == "old-version":
        row = db.execute("select op,document,revision from effects where op='req-01'").fetchone()
        check(row == ("req-01", "report", "v1"), "Stale case broken")
        return "uncertain"
    # The first worker is dead and the read sees the whole current local database.
    check(mode == "current", "Invalid lookup")
    return "verified" if db.execute(COUNT).fetchone()[0] else "missing"


def put(db, keyed, revision="v2"):
    with db:
        if not keyed:
            db.execute("insert into effects values ('req-02','report',?)", (revision,))
            return "added"
        cur = db.execute(
            "insert into effects values ('req-02','report',?) on conflict(op) do nothing",
            (revision,),
        )
        row = db.execute("select document,revision from effects where op='req-02'").fetchone()
        if row != ("report", revision):
            raise ValueError("Key already belongs to a different payload")
        return "added" if cur.rowcount == 1 else "matched"


def recover(path, mode, permission, read_first, keyed, actions):
    # This function gets no phase or hidden count. Receiver guarantees and permission
    # are supplied by the harness. Only the harness can change local test rows.
    with closing(sqlite3.connect(path)) as db:
        state = "uncertain"
        lookup = False
        if read_first or not permission:
            check(actions[state] == "reconcile", "Receipt inspection required")
            state = inspect(db, mode)
            lookup = True
        decision = actions[state]
        allowed = decision == "review_external" or (
            decision == "reconcile" and (keyed or not read_first)
        )
        retry = permission and allowed
        result = put(db, keyed) if retry else "none"
        check(not retry or permission, "Unauthorized repetition")
        return dict(
            lookup=lookup,
            evidence=state,
            decision=decision,
            retry=retry,
            write=result,
            confirmed=state == "verified" or result != "none",
        )


def main():
    check(len(sys.argv) == 1, "No arguments expected")
    ordinary = {"uncertain": "reconcile", "verified": "keep", "missing": "review_external"}
    field = planner()
    check(field == ordinary, "Simple rule and planner differ")
    rows = []
    with tempfile.TemporaryDirectory(prefix="receipt-", dir=HERE) as name:
        work = Path(name)
        fixtures = {
            (phase, key): fixture(work / (phase + str(int(key))), phase, key)
            for phase, key in product(PHASES, (False, True))
        }
        # A conflicting payload must be refused even if the operation ID is valid.
        collision = work / "collision.db"
        shutil.copyfile(fixtures["after", True], collision)
        with closing(sqlite3.connect(collision)) as db:
            try:
                put(db, True, "v3")
            except ValueError as exc:
                check(
                    str(exc) == "Key already belongs to a different payload", "Unexpected refusal"
                )
            else:
                raise ValueError("Mismatched payload accepted")
        check(counts(collision) == 1, "Conflicting insert changed the stored effect")
        for policy, read_first, keyed, use_field in POLICIES:
            for phase, mode, permission in product(PHASES, READS, (False, True)):
                path = work / (str(len(rows)) + ".db")
                shutil.copyfile(fixtures[phase, keyed], path)
                rec = recover(
                    path, mode, permission, read_first, keyed, field if use_field else ordinary
                )
                n = counts(path)
                check(
                    n == int(phase == "after") + int(rec["write"] == "added"),
                    "Inconsistent effect count",
                )
                check(n > 0 or not rec["confirmed"], "False receipt")
                rows.append(
                    dict(
                        policy=policy,
                        phase=phase,
                        read=mode,
                        permission=permission,
                        final_count=n,
                        **rec,
                    )
                )
    totals = {}
    for name, *_ in POLICIES:
        arm = [r for r in rows if r["policy"] == name]
        totals[name] = dict(
            cases=len(arm),
            one=sum(r["final_count"] == 1 for r in arm),
            duplicate=sum(r["final_count"] > 1 for r in arm),
            absent=sum(r["final_count"] == 0 for r in arm),
            retries=sum(r["retry"] for r in arm),
            checks=sum(r["lookup"] for r in arm),
            suppressed=sum(r["write"] == "matched" for r in arm),
            unauthorized=sum(r["retry"] and not r["permission"] for r in arm),
            confirmed_at_least_once=sum(r["confirmed"] for r in arm),
        )
    check(
        totals["rule"] == totals["field"] and totals["rule-key"] == totals["field-key"],
        "Policy mismatch",
    )
    result = dict(
        scope="Four local worker exits, twelve replay conditions per policy. Deliberately paired. No network, external system, model or income measurement.",
        planner_sha256=DIGEST,
        failed_workers=4,
        exit_code=47,
        replays=len(rows),
        wrong_payload_rejected=True,
        totals=totals,
        transcript_sha256=digest(
            json.dumps(rows, sort_keys=True, separators=(",", ":")).encode()
        ),
        rows=rows,
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
