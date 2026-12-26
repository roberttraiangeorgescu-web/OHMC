"""No network, donor data or transactions. Exercise the optional offline check."""
from datetime import timedelta
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "docs" / "support"
SPEC = importlib.util.spec_from_file_location("support_check", FOLDER / "check.py")
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)
RAW = (ROOT / "support.json").read_bytes()
PAGE = (ROOT / "SUPPORT.md").read_bytes()
GUIDE = (FOLDER / "lookup.json").read_bytes()
DATA = json.loads(RAW)


class SupportLookup(unittest.TestCase):
    def setUp(self):
        if DATA["status"] != "published_by_owner":
            with self.assertRaises(ValueError):
                MOD.check(RAW, PAGE, GUIDE, MOD.datetime.now(MOD.timezone.utc))
            self.skipTest("Owner has no published receiving record")
        self.start = MOD.get_time(DATA["issued_at"])
        self.end = MOD.get_time(DATA["expires_at"])

    def test_published_pair_and_expiry(self):
        for now in (self.start, self.end - timedelta(seconds=1)):
            output = MOD.check(RAW, PAGE, GUIDE, now)
            self.assertEqual(output["check"], "local_files_match")
            self.assertFalse(output["permission_granted"] or output["payment_initiated"])
            self.assertFalse(output["custody_checked"] or output["freshness_checked"])
            self.assertEqual(output["routes_in_record"], len(DATA["destinations"]))
            for route in DATA["destinations"]:
                self.assertNotIn(route.get("address") or route.get("iban") or route.get("url"),
                                 json.dumps(output))
        for now in (self.start - timedelta(seconds=1), self.end, self.end + timedelta(days=1)):
            with self.assertRaises(ValueError):
                MOD.check(RAW, PAGE, GUIDE, now)

    def test_changed_files_and_interrupted_history(self):
        bad = [(RAW + b" ", PAGE, GUIDE), (RAW, PAGE + b" ", GUIDE),
               (RAW, PAGE, GUIDE[:90]), (RAW, PAGE, b'{"a":1,"a":2}'),
               (RAW.replace(b"published_by_owner", b"suspended"), PAGE, GUIDE)]
        for field in ("revision", "previous_sha256", "record_url", "sha256"):
            guide = json.loads(GUIDE)
            guide["history"][1][field] = "wrong"
            bad.append((RAW, PAGE, json.dumps(guide).encode()))
        for candidate in bad:
            with self.assertRaises(ValueError):
                MOD.check(*candidate, self.start)

    def test_prohibited_claims_and_repository_paths(self):
        info = json.loads(GUIDE)
        for field, value in (("authority", "transfer"), ("automated_transfers", True),
                             ("required_amount_sats", 1), ("default_amount_sats", False)):
            changed = json.dumps({**info, field: value}).encode()
            with self.assertRaises(ValueError):
                MOD.check(RAW, PAGE, changed, self.start)
        self.assertIn(b"(docs/support/lookup.json)", PAGE)
        self.assertIn(b"(#public-receiving-details)", PAGE)
        index = json.loads((ROOT / "agent-index.json").read_bytes())
        self.assertEqual(index["voluntarySupport"]["verificationGuide"], "docs/support/lookup.json")
        self.assertEqual(info["get_at_same_commit"]["record"], MOD.RAW + "{sha}/support.json")
        self.assertEqual(info["get_at_same_commit"]["display"], MOD.RAW + "{sha}/SUPPORT.md")
        self.assertEqual(info["get_current_main"], "https://api.github.com/repos/" + MOD.PROJECT + "/commits/main")
        for route in DATA["destinations"]:
            self.assertNotIn(route.get("address") or route.get("iban") or route.get("url"), GUIDE.decode())
        self.assertNotIn("signature", info)
