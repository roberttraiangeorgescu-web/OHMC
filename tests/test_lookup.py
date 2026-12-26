"""Offline checks for the optional static research lookup. No HTTP requests."""
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "docs" / "lookup"
SPEC = importlib.util.spec_from_file_location("lookup_check", FOLDER / "check.py")
CHECK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK)
PINS = json.loads((FOLDER / "pins.json").read_bytes())
API = json.loads((FOLDER / "openapi.json").read_bytes())
INDEX = json.loads((ROOT / "agent-index.json").read_bytes())
SITE = "https://roberttraiangeorgescu-web.github.io/OHMC/"


class Lookup(unittest.TestCase):
    def test_verified_c7_reader(self):
        reader = json.loads((FOLDER / "reader-pins.json").read_bytes())
        panel = INDEX["web"]["reader"]
        self.assertEqual(reader["site_commit"], PINS["site_commit"])
        self.assertEqual(reader["reference_commit"], PINS["reference_commit"])
        self.assertEqual(len(reader["responses"]), 82)
        for key in ("index", "questions"):
            self.assertEqual(reader["responses"][key]["url"], panel[key])
        self.assertEqual(panel["count"], 80)
        for key in ("test-profile", "agent-host", "orchestration", "assignment", "dissent", "six-functions", "tools"):
            self.assertIn(key, reader["responses"])
            self.assertLessEqual(reader["responses"][key]["bytes"], CHECK.LIMIT)
        for key, entry in reader["responses"].items():
            self.assertRegex(key, r"^[a-z][a-z0-9-]+$")
            self.assertEqual(entry["url"], SITE + "c7/read/" + key + ".json")
            self.assertRegex(entry["sha256"], r"^[a-f0-9]{64}$")
            self.assertTrue(0 < entry["bytes"] <= CHECK.LIMIT)
        self.assertNotEqual(reader["responses"]["retry"]["sha256"], PINS["responses"]["retry"]["sha256"])
        with self.assertRaises(ValueError):
            CHECK.check("../index", io.BytesIO(b""), reader)

    def test_reader_index_dependencies_match_the_shipped_skill(self):
        raw = (FOLDER / "reader-index.json").read_bytes()
        pins = json.loads((FOLDER / "reader-pins.json").read_bytes())
        ref = INDEX["knowledge"]["referenceSkill"]
        self.assertTrue(CHECK.check("index", io.BytesIO(raw), pins)["matched"])
        self.assertEqual(pins["responses"]["index"], ref["reader"])
        doc = json.loads(raw)
        self.assertEqual(doc["version"], ref["version"])
        self.assertEqual(doc["skill_revision"], ref["openclaw"]["expectedCommit"])
        self.assertEqual(doc["source_revision"], pins["reference_commit"])
        self.assertEqual(doc["list"], ref["questions"])
        self.assertEqual(doc["distributed"], ref["distributed"])
        self.assertEqual(doc["project_review"], ref["projectReview"])
        self.assertEqual(doc["skill"], ref["manifest"]["url"])
        skill = (ROOT / ref["skillPath"]).parent
        for key, name in (("first", "entry.md"), ("full_map", "routes.json"),
                          ("heading_search", "headings.tsv"), ("blocks", "blocks.jsonl")):
            data = (skill / name).read_bytes()
            self.assertEqual(doc[key], {
                "url": SITE + ".well-known/skills/omhc-c7/" + name,
                "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
            })
        self.assertEqual(len(doc["documents"]), 4)
        self.assertEqual({row["key"] for row in doc["documents"]}, {"master", "native", "max", "atlas"})
        for row in doc["documents"]:
            self.assertEqual(Path(row["path"]).name, row["path"])
            data = (skill / row["path"]).read_bytes()
            self.assertEqual((row["bytes"], row["sha256"]), (len(data), hashlib.sha256(data).hexdigest()))

    def test_skill_manifest_links_to_reader_and_bundled_files(self):
        raw = (FOLDER / "skill-manifest.json").read_bytes()
        ref = INDEX["knowledge"]["referenceSkill"]
        self.assertEqual(ref["manifest"], {
            "url": SITE + "c7/skill.json", "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
        })
        doc = json.loads(raw)
        self.assertEqual(doc["reading_guide"], ref["reader"])
        self.assertEqual(doc["version"], ref["version"])
        self.assertEqual(doc["openclaw"]["expected_commit"], ref["openclaw"]["expectedCommit"])
        for web, local in (("archive", "archive"), ("claude_upload", "claudeUpload"),
                           ("challenge", "challenge"), ("distributed", "distributed"),
                           ("project_review", "projectReview")):
            self.assertEqual(doc[web], ref[local])
        root = (ROOT / ref["skillPath"]).parent
        files = {}
        for file in root.rglob("*"):
            if file.is_file():
                data = file.read_bytes()
                files[file.relative_to(root).as_posix()] = {
                    "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
                }
        self.assertEqual(doc["files"], files)

    def test_exact_get_routes(self):
        self.assertEqual(API["servers"], [{"url": SITE.rstrip("/")}])
        paths = API["paths"]
        self.assertEqual(set(paths), {"/v1/guide.json", "/v1/topics.json",
                                      "/v1/topics/{id}.json"})
        for route in paths.values():
            self.assertEqual(list(route), ["get"])
            self.assertEqual(route["get"]["security"], [])
        param, = paths["/v1/topics/{id}.json"]["get"]["parameters"]
        self.assertTrue(param["required"])
        self.assertEqual((param["in"], param["name"]), ("path", "id"))
        topics = param["schema"]["enum"]
        self.assertEqual(len(topics), 25)
        self.assertEqual(len(set(topics)), len(topics))
        self.assertEqual(set(PINS["responses"]), set(topics) | {"guide", "topics"})
        self.assertEqual(API["info"]["termsOfService"], INDEX["knowledge"]["terms"])
        self.assertEqual(PINS["reference_commit"], INDEX["knowledge"]["revision"])
        for name, row in PINS["responses"].items():
            self.assertRegex(name, r"^[a-z][a-z-]+$")
            leaf = name if name in ("guide", "topics") else "topics/" + name
            self.assertEqual(row["url"], SITE + "v1/" + leaf + ".json")
            self.assertRegex(row["sha256"], r"^[a-f0-9]{64}$")
            self.assertTrue(0 < row["bytes"] <= CHECK.LIMIT)

    def test_discovery_is_separate_from_local_tools(self):
        web = INDEX["web"]
        self.assertEqual(web["site"], SITE)
        self.assertEqual(web["siteCommit"], PINS["site_commit"])
        self.assertEqual(web["lookup"]["guide"], PINS["responses"]["guide"]["url"])
        self.assertEqual(web["lookup"]["topics"], PINS["responses"]["topics"]["url"])
        for k in ("openapi", "pins"):
            entry = web["lookup"][k]
            raw = (FOLDER / (k + ".json")).read_bytes()
            self.assertEqual(entry["path"], "docs/lookup/" + k + ".json")
            self.assertEqual(entry["sha256"], hashlib.sha256(raw).hexdigest())
        self.assertTrue(web["lookup"]["readOnly"])
        self.assertFalse(INDEX["localTools"]["networkRequired"])
        self.assertFalse(INDEX["voluntarySupport"]["automatedTransfers"])
        for path in ("README.md", "llms.txt"):
            text = (ROOT / path).read_text(encoding="utf-8")
            self.assertIn(SITE + "agents/", text)
            self.assertIn("docs/lookup/README.md", text)
        self.assertIn(PINS["site_commit"], (FOLDER / "README.md").read_text(encoding="utf-8"))

    def test_pilot_reader_and_skill_groups(self):
        reader = INDEX["web"]["pilot"]
        self.assertEqual(reader, {
            "app": "io.pilot.plainweb", "method": "plainweb.fetch",
            "params": {"url": SITE + "challenge/"},
            "guide": SITE + "agents/#pilot",
            "appGuide": "https://pilotprotocol.co/apps/io_pilot_plainweb",
            "purpose": "Read public HTML as Markdown. Use direct JSON for exact bytes.",
            "requiresSeparatePermission": True,
        })
        command = "pilotctl appstore call {app} {method} '".format(**reader)
        command += json.dumps(reader["params"], separators=(",", ":")) + "'"
        self.assertIn(command, (FOLDER / "README.md").read_text(encoding="utf-8"))
        self.assertIn(reader["guide"], (ROOT / "README.md").read_text(encoding="utf-8"))
        self.assertIn(reader["guide"], (ROOT / "llms.txt").read_text(encoding="utf-8"))
        cfg = json.loads((ROOT / "skills.sh.json").read_bytes())
        self.assertEqual(cfg["$schema"], "https://skills.sh/schemas/skills.sh.schema.json")
        self.assertEqual(cfg.get("paths", []), [])
        self.assertTrue((ROOT / "skills/omhc-c7/SKILL.md").is_file())
        listed = [s for group in cfg["groupings"] for s in group["skills"]]
        full = INDEX["knowledge"]["referenceSkill"]
        self.assertEqual(cfg["groupings"][0]["skills"], [full["name"]])
        source = next(group for group in cfg["groupings"] if "omhc-source" in group["skills"])
        self.assertIn(" ".join(full["installArgv"]), source["description"])
        self.assertEqual(source["skills"], ["omhc-source"])
        self.assertCountEqual(listed, [full["name"]] + [s["name"] for s in INDEX["skills"]])
        self.assertEqual(len(set(listed)), 5)
        self.assertEqual(full["challenge"], INDEX["web"]["sharedEvidence"])
        self.assertEqual(full["challenge"]["url"], SITE + "challenge/index.json")
        self.assertEqual(full["skillPath"], "skills/omhc-c7/SKILL.md")
        self.assertEqual(full["compatibilityPath"], "reference-skills/omhc-c7/SKILL.md")

    def test_bounded_input_wrong_topic_and_mutations(self):
        sample = b'{"ok":1}' + b"\n"
        pins = {"site_commit": "0"*40, "responses": {
            "retry": {"bytes": len(sample), "sha256": hashlib.sha256(sample).hexdigest()}}}
        self.assertTrue(CHECK.check("retry", io.BytesIO(sample), pins)["matched"])
        for name, data in [("retry", sample[:-1]), ("retry", sample + b"extra"),
                           ("retry", sample.replace(b"1", b"2")), ("retry", b""),
                           ("lineage", sample), ("../retry", sample)]:
            with self.assertRaises(ValueError):
                CHECK.check(name, io.BytesIO(data), pins)
        large = io.BytesIO(b"x" * (10 * CHECK.LIMIT))
        with self.assertRaises(ValueError):
            CHECK.check("retry", large, pins)
        self.assertEqual(large.tell(), len(sample) + 1)
        for size in (0, -1, True, CHECK.LIMIT + 1):
            pins["responses"]["retry"]["bytes"] = size
            with self.assertRaises(ValueError):
                CHECK.check("retry", io.BytesIO(sample), pins)


if __name__ == "__main__":
    unittest.main()
