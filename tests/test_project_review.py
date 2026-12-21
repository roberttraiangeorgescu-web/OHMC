"""Synthetic comparisons only. No model calls or access to user projects."""
import copy
import itertools
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/project_review.py"
module = runpy.run_path(str(SCRIPT))
begin, finish, check, decode = (module[n] for n in ("begin", "finish", "check", "decode"))


def example(stem):
    return json.loads((ROOT / "docs" / "review" / ("project-" + stem + ".json")).read_bytes())


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.b = example("before")
        self.a = example("after")
        self.initial = begin(self.b)

    def close(self, b, a):
        pending = begin(b)
        return finish(pending, dict(a, before_sha256=pending["before_sha256"]))

    def test_exact_example_preserves_the_tradeoff(self):
        record = finish(self.initial, self.a)
        self.assertEqual(check(record), example("review"))
        self.assertEqual((record["outcome"], record["reason"]), ("inconclusive", "tradeoff"))
        self.assertIsNone(self.initial["after"])
        self.assertIsNone(self.initial["outcome"])

    def test_directions_and_costs_include_zero(self):
        # Independent order table. Rows are better/same/worse quality, columns cheaper/same/dearer.
        table = (("positive", "positive", "inconclusive"),
                 ("positive", "neutral", "negative"),
                 ("inconclusive", "negative", "negative"))
        for direction, v, cost in itertools.product(("higher", "lower"), (0, 2, 4), (0, 300, 600)):
            row = (0, 2, 4).index(v)
            if direction == "higher":
                row = 2 - row
            answer = self.close(dict(self.b, direction=direction), dict(self.a, value=v, cost=cost))
            self.assertEqual(answer["outcome"], table[row][(0, 300, 600).index(cost)])
            self.assertEqual(check(answer), answer)

    def test_weak_evidence_never_scores_a_gain(self):
        for field, value, reason in [
            ("result", "stopped", "stopped"), ("result", "failed", "failed"),
            ("verified", False, "unverified"), ("evidence", None, "unverified"),
            ("comparable", False, "conditions_changed"), ("conditions", "other", "conditions_changed"),
            ("cost", 601, "outside_budget"), ("value", None, "incomplete_data"),
            ("cost", None, "incomplete_data"),
        ]:
            after = dict(self.a, cost=100)
            after[field] = value
            got = finish(self.initial, after)
            self.assertEqual((got["outcome"], got["reason"]), ("inconclusive", reason))
        for delta in [{"kind": "estimate"}, {"value": None}, {"cost": None}, {"evidence": None},
                      {"cost": 601}, dict(kind="unavailable", value=None, cost=None, evidence=None)]:
            before = dict(self.b, baseline={**self.b["baseline"], **delta})
            result = self.close(before, dict(self.a, cost=100))
            self.assertEqual(result["outcome"], "inconclusive")

    def test_invalid_input_and_extra_keys_are_rejected(self):
        for value in (True, False, -1, 0.1, 9007199254740992, "2", [], {}):
            with self.assertRaises(ValueError):
                finish(self.initial, dict(self.a, value=value))
        for patch in ({"verified": 1}, {"comparable": "yes"}, {"outcome": "positive"},
                      {"project": "wrong"}, {"before_sha256": "0"*64}, {"conditions": "bad\n"},
                      {"evidence": "https://example.invalid"}, {"result": "other"}):
            with self.assertRaises(ValueError):
                finish(self.initial, {**self.a, **patch})
        for patch in ({"budget": 0}, {"project": "../test"}, {"comment": "unrelated"},
                      {"baseline": dict(self.b["baseline"], kind="unavailable")}):
            with self.assertRaises(ValueError):
                begin({**self.b, **patch})
        for raw in (b'{"k":true,"k":false}', b'{"a":{"k":1,"k":1}}', b"x"*16385, b'\xff'):
            with self.assertRaises(ValueError):
                decode(raw)

    def test_recomputes_before_and_result(self):
        for path, replacement in [(("before", "metric"), "other"), (("before_sha256",), "f"*64),
                                  (("state",), "pending"), (("outcome",), "positive"),
                                  (("reason",), "tie"), (("after", "cost"), 200)]:
            changed = copy.deepcopy(example("review"))
            target = changed if len(path) == 1 else changed[path[0]]
            target[path[-1]] = replacement
            with self.assertRaises(ValueError):
                check(changed)

    def cli(self, op, dest, data=None, fail=False):
        args = [sys.executable, "-I", "-B", str(SCRIPT), op, str(dest)]
        raw = None
        if data is not None:
            args.append("-")
            raw = json.dumps(data).encode()
        p = subprocess.run(args, input=raw, capture_output=True, timeout=30)
        self.assertEqual(p.returncode, 2 if fail else 0, p.stderr)
        if fail:
            self.assertEqual(p.stdout, b"")
            return
        return json.loads(p.stdout)

    def test_restarts_identical_retries_and_conflicting_retries(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d) / "local"
            self.cli("status", folder, fail=True)
            self.assertFalse(folder.exists())
            x = self.cli("begin", folder, self.b)
            self.assertEqual(x["state"], "pending")
            self.assertEqual(x, self.cli("status", folder))
            self.assertEqual(x, self.cli("begin", folder, self.b))
            self.cli("begin", folder, dict(self.b, budget=500), fail=True)
            self.cli("finish", folder, dict(self.a, project="other"), fail=True)
            self.assertFalse((folder / "review.json").exists())
            closed = self.cli("finish", folder, self.a)
            self.assertEqual(closed["reason"], "tradeoff")
            original = {f.name: f.read_bytes() for f in folder.iterdir()}
            self.assertEqual(set(original), {"before.json", "review.json"})
            self.assertEqual(closed, self.cli("finish", folder, self.a))
            self.assertEqual(closed, self.cli("status", folder))
            self.assertEqual(closed, self.cli("begin", folder, self.b))
            self.assertEqual(closed, self.cli("check", folder / "review.json"))
            self.cli("finish", folder, dict(self.a, cost=200), fail=True)
            self.assertEqual(original, {f.name: f.read_bytes() for f in folder.iterdir()})
            (folder / "before.json").write_text(json.dumps(begin(dict(self.b, budget=450))), encoding="utf-8")
            self.cli("status", folder, fail=True)
            (folder / "before.json").write_bytes(original["before.json"])
            (folder / "review.json").write_bytes(b"{")
            self.cli("status", folder, fail=True)
            self.cli("finish", folder, self.a, fail=True)
            self.assertEqual((folder / "review.json").read_bytes(), b"{")


if __name__ == "__main__":
    unittest.main()
