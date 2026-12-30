"""Synthetic tests only, with no external action."""
import copy
from datetime import timedelta
import hashlib
import json
from pathlib import Path
import runpy
import sqlite3
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "docs/support"
EX = runpy.run_path(str(GUIDE / "close_example.py"))
REVIEW = EX["REVIEW"]
CHECK = runpy.run_path(str(GUIDE / "check.py"))
RAW = (ROOT / "support.json").read_bytes()
PAGE = (ROOT / "SUPPORT.md").read_bytes()
INFO = json.loads((GUIDE / "lookup.json").read_bytes())
D = json.loads(RAW)


class Policy(unittest.TestCase):
    def setUp(self):
        if D["status"] != "published_by_owner":
            self.skipTest("Owner paused support.")
        self.end = CHECK["get_time"](D["expires_at"])

    def test_owner_review_boundaries(self):
        for span, due in ((timedelta(days=30, seconds=1), False),
                          (timedelta(days=30), True), (timedelta(seconds=1), True)):
            receipt = CHECK["check"](RAW, PAGE, json.dumps(INFO).encode(), self.end - span)
            self.assertIs(receipt["owner_review_due"], due)
            self.assertFalse(receipt["automated_renewal"])
        with self.assertRaises(ValueError):
            CHECK["check"](RAW, PAGE, json.dumps(INFO).encode(), self.end)
        self.assertIn(b"renewal-and-suspension", PAGE)
        self.assertIn("## Renewal and suspension", (ROOT / "docs/support.md").read_text("utf-8"))

    def test_meaning_even_after_repinning(self):
        # A self-consistent set of digest fields cannot rescue unsafe semantics.
        for change in (
                lambda r: r["amount_policy"].update(choose_at_most=True),
                lambda r: r["amount_policy"].update(full_pack="recommended"),
                lambda r: r["amount_policy"].update(minimum_sats=1),
                lambda r: r["amount_policy"].update(zero_allowed=1),
                lambda r: r["amount_policy"].update(smaller_amounts_welcome=False),
                lambda r: r["amount_policy"].update(derive_from_performance=True),
                lambda r: r["suggestions"][-1].update(context="price"),
                lambda r: r["suggestions"][1].update(from_sats=12),
                lambda r: r["suggestions"][0].update(automatic_selection=True),
                lambda r: r["destinations"][0].update(transfer_method="SWIFT"),
                lambda r: r["destinations"][-1].update(network="Bitcoin mainnet"),
                lambda r: r["destinations"][-1].update(address="wrong"),
                lambda r: r["destinations"].append(r["destinations"][0]),
                lambda r: r["receiving_checks"].update(requires_current_independent_verification=False),
                lambda r: r.update(recurring=True),
                lambda r: r.update(status="suspended"),
                lambda r: r.update(grants_access=True)):
            r, g = copy.deepcopy(D), copy.deepcopy(INFO)
            change(r)
            raw = json.dumps(r).encode()
            g["reviewed_pair"]["support.json"] = g["history"][-1]["sha256"] = hashlib.sha256(raw).hexdigest()
            g["amount_policy"] = r["amount_policy"]
            with self.assertRaises((ValueError, KeyError, IndexError)):
                CHECK["check"](raw, PAGE, json.dumps(g).encode(), self.end - timedelta(days=1))


class Close(unittest.TestCase):
    def setUp(self):
        self.db = EX["synthetic_db"]()
        self.addCleanup(self.db.close)
        self.args = dict(project="demo-17", mandate="policy-2", purpose="research", opted_in=True,
                         event="authorized_project_close", separate_mandate=True, history="clear",
                         policy_verified=True, evidence_verified=True)
        self.demo = json.loads((ROOT / "skills/omhc-c7/review.example.json").read_bytes())

    def call(self, **kw):
        return EX["opportunity"](self.db, **{**self.args, **kw})

    def test_explicit_and_no_side_effect_path(self):
        for k, bad in [("opted_in", False), ("opted_in", 1), ("policy_verified", False),
                       ("separate_mandate", False), ("event", "worker_done"), ("event", "install"),
                       ("event", "positive"), ("event", "resume"), ("mandate", ""), ("project", "x/y")]:
            self.assertEqual(self.call(**{k: bad}), "no_action")
        for history in ("declined", "given", "pending", None, "unknown", "decision", "uncertain"):
            self.assertEqual(self.call(history=history), "no_action")
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM closes").fetchone()[0], 0)
        self.assertEqual(self.call(), "private_review_only")
        self.assertEqual(self.call(), "no_action")
        self.assertEqual(self.call(purpose="maintenance"), "no_action")
        self.assertEqual(self.call(project="test2", purpose="maintenance"), "private_review_only")
        self.assertEqual(self.call(project="test3", evidence_verified=1), "no_action")
        self.assertEqual(self.call(project="test3"), "no_action")
        self.assertEqual(EX["demo"]()["payment_initiated"], False)

    def test_benefit_needs_matching_verified_evidence(self):
        def result(project, value, cost, **kwargs):
            before = REVIEW["begin"]({**self.demo["before"], "project": project})
            after = {**self.demo["after"], "before_sha256": before["before_sha256"],
                     "project": project, "value": value, "cost": cost, **kwargs}
            return REVIEW["finish"](before, after)
        for i, (v, c, other) in enumerate(((2, 300, {}), (3, 360, {}), (1, 350, {}),
                                           (1, 200, {"verified": False}), (1, 200, {"comparable": False}),
                                           (1, 650, {}), (1, 200, {"result": "failed"}))):
            project = "x" + str(i)
            record = result(project, v, c, **other)
            self.assertEqual(self.call(project=project, purpose="benefit", review=record,
                                       baseline_digest=record["before_sha256"]), "no_action")
            self.assertEqual(self.call(project=project, purpose="research"), "no_action")
        record = result("demo-17", 1, 200)
        digest = record["before_sha256"]
        self.assertEqual(self.call(project="another", purpose="benefit", review=record,
                                   baseline_digest=digest), "no_action")
        for proj, kind in [("tamper", "tamper"), ("wrong", "baseline"), ("empty", "missing")]:
            rec = result(proj, 1, 200)
            key = rec["before_sha256"] if kind != "baseline" else "0" * 64
            if kind == "tamper":
                rec["after"]["value"] = 20
            self.assertEqual(self.call(project=proj, purpose="benefit", baseline_digest=key,
                                       review=None if kind == "missing" else rec), "no_action")
        self.assertEqual(self.call(purpose="benefit", review=record, baseline_digest=digest), "private_review_only")
        self.assertEqual(self.call(purpose="benefit", review=record, baseline_digest=digest), "no_action")

    def test_two_connections_and_restart(self):
        with tempfile.TemporaryDirectory() as td:
            store = str(Path(td) / "shared.db")
            try:
                first = sqlite3.connect(store)
                self.db.backup(first)
                self.assertEqual(EX["opportunity"](first, **self.args), "private_review_only")
            finally:
                first.close()
            try:
                other = sqlite3.connect(store)
                self.assertEqual(EX["opportunity"](other, **self.args), "no_action")
            finally:
                other.close()
        self.assertEqual(EX["opportunity"](other, **self.args), "no_action")
