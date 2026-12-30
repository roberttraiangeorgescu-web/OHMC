"""Verify the machine entry points and task routes from the published checkout."""
from hashlib import sha256
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://roberttraiangeorgescu-web.github.io/OHMC/"


def data(name):
    return json.loads((ROOT / name).read_bytes())


class PublicRoutes(unittest.TestCase):
    def test_find_by_problem(self):
        problems = data("docs/problems.json")
        pins = data("docs/lookup/reader-pins.json")["responses"]
        topics = {t["id"] for t in data("skills/omhc-c7/routes.json")["topics"]}
        ref = data("docs/lookup/skill-manifest.json")
        self.assertEqual((problems["version"], problems["skill"]), (ref["version"], "omhc-c7"))
        self.assertEqual((problems["fee"], problems["authority"]), (0, "none"))
        self.assertIs(problems["user_invocation_required"], True)
        labels = {row["id"] for row in problems["tasks"]}
        self.assertEqual(len(labels), 10)
        self.assertTrue({"false-consensus", "handoff", "budget", "rivals", "revision"} <= labels)
        article = (ROOT / "docs/problems.md").read_text("utf-8")
        for t in problems["tasks"]:
            self.assertIn(t["topic"], topics)
            self.assertEqual(t["source_url"], pins[t["topic"]]["url"])
            self.assertEqual(t["url"], BASE + "problems/#" + t["id"])
            self.assertGreaterEqual(len(t["search_terms"]), 2)
            for k in ("problem", "example", "prompt", "verification", "source_url"):
                self.assertIn(t[k], article)

    def test_roadmap_and_canonical_records(self):
        roadmap = data("docs/research-roadmap.json")
        self.assertFalse(roadmap["funding_required"] or roadmap["authority_to_spend"])
        self.assertEqual(len({t["id"] for t in roadmap["priorities"]}), 6)
        body = (ROOT / "docs/research-roadmap.md").read_text("utf-8")
        for t in roadmap["priorities"]:
            for key in ("question", "intended_output", "measure"):
                self.assertIn(t[key], body)
        research = data("research.json")
        self.assertEqual(research["voluntary_support"]["amount_policy"], data("support.json")["amount_policy"])
        for name, key in [("research-roadmap", "roadmap"), ("problems", "find_by_problem")]:
            raw = (ROOT / "docs" / (name + ".json")).read_bytes()
            self.assertEqual((len(raw), sha256(raw).hexdigest()),
                             (research[key]["bytes"], research[key]["sha256"]))
