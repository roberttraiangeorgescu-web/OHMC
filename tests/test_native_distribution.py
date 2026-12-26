"""Offline release checks. No plugin install, inference, donation or agent task."""
from contextlib import redirect_stdout
import hashlib
import io
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/omhc-c7"
PLUGIN = ROOT / "plugins/omhc-c7"
CHECK = ROOT / "docs/lookup/verify_c7.py"


def data(path):
    return json.loads((ROOT / path).read_bytes())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class NativeC7(unittest.TestCase):
    def test_marketplaces_reach_one_c7(self):
        codex = data(".agents/plugins/marketplace.json")
        claude = data(".claude-plugin/marketplace.json")
        how = data("docs/lookup/install.json")
        for host, market in (("codex", codex), ("claude_code", claude)):
            matches = [p for p in market["plugins"] if p["name"] == "omhc-c7"]
            self.assertEqual(len(matches), 1)
            location = matches[0]["source"]
            if host == "codex":
                self.assertEqual(location["source"], "local")
                location = location["path"]
            self.assertEqual((ROOT / location).resolve(), PLUGIN)
            self.assertEqual(how["plugin"], "omhc-c7@" + market["name"])
            self.assertEqual(how[host]["argv"][-1][-1], how["plugin"])
            self.assertIn(" ".join(how[host]["argv"][-1]),
                          (ROOT / "docs/native-distribution.md").read_text(encoding="utf-8"))
        self.assertEqual(how["plugin_skill"], "omhc-c7:omhc-c7")
        ref = data("agent-index.json")["knowledge"]["referenceSkill"]
        self.assertEqual(ref["nativeInstallation"]["sha256"], digest(ROOT / "docs/lookup/install.json"))
        self.assertEqual(ref["nativePlugin"]["archives"], how["archives"])
        self.assertEqual(ref["openclaw"]["expectedCommit"], how["source_revision"])
        self.assertEqual(how["verifier"]["sha256"], digest(CHECK))
        self.assertEqual(how["skill"], "omhc-c7")
        self.assertEqual(how["version"], "1.5.0")
        self.assertFalse(how["official_directory_submission"])
        self.assertFalse(how["hosted_upload_verified"])

    def test_host_scope_and_rights(self):
        how = data("docs/lookup/install.json")
        entry = data("skills/omhc-c7/activation.json")
        policy = how["activation"]
        self.assertEqual(policy, entry["invocation"])
        self.assertEqual(policy["default_on_user_request"], "full")
        self.assertEqual(policy["overlay"], "MAX Frontier v2.2.0")
        for key in ("installation_activates", "mention_activates", "quotation_activates",
                    "grants_authority", "starts_workers", "automatic_payment"):
            self.assertIs(policy[key], False)
        for key in ("narrower_request_controls", "pause_suspends", "withdrawal_ends",
                    "requires_current_intent_after_context_loss"):
            self.assertIs(policy[key], True)
        self.assertEqual(how["cost"], 0)
        self.assertFalse(how["payment_executor"] or how["donation_required"])
        self.assertEqual(how["authority"], "none")
        portable = data("plugins/omhc-c7/plugin.json")
        other = data("plugins/omhc-c7/.claude-plugin/plugin.json")
        self.assertEqual(portable["license"], "LicenseRef-OMHC-C7")
        for k in ("name", "version", "license", "homepage", "repository", "author"):
            self.assertEqual(portable[k], other[k])
        for doc in (portable, other):
            self.assertFalse(set(doc) & {"hooks", "mcpServers", "commands", "agents", "apps"})
        ext = portable["extensions"]["com.openai"]
        self.assertFalse(ext["review"]["commerce"])
        self.assertEqual(ext["interface"]["capabilities"], [])
        for k, field in (("privacyPolicyURL", "privacy"), ("termsOfServiceURL", "terms"),
                         ("supportURL", "help")):
            self.assertEqual(ext["interface"][k], how[field])
        self.assertEqual((PLUGIN / "LICENSE").read_bytes(), (SKILL / "LICENSE").read_bytes())

    def test_startup_exact_text_and_no_partial_output(self):
        def start(folder):
            return subprocess.run([sys.executable, "-B", str(CHECK), str(folder), "--startup"],
                                  capture_output=True, timeout=30)
        guide = data("skills/omhc-c7/activation.json")
        rows = {r["id"]: r for r in guide["ranges"]}
        self.assertEqual(len(set(guide["full_start"])), 9)
        expected = []
        for name in guide["full_start"]:
            row = rows[name]
            path = guide["works"][row["source"]]
            start_line, end_line = row["lines"]
            lines = (SKILL / path).read_bytes().splitlines(keepends=True)
            expected.append(f"--- {name} {path} {start_line} {end_line} ---\n".encode())
            expected.append(b"".join(lines[start_line-1:end_line]) + b"\n")
        result = start(PLUGIN / "skills/omhc-c7")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.replace(b"\r\n", b"\n"), b"".join(expected))
        with tempfile.TemporaryDirectory() as td:
            copy = shutil.copytree(SKILL, Path(td) / "omhc-c7")
            atlas = copy / guide["works"]["atlas"]
            atlas.write_bytes(atlas.read_bytes()[:-1])
            bad = start(copy)
            self.assertEqual(bad.returncode, 2)
            self.assertEqual(bad.stdout, b"")

    def test_archives_match_skill_and_exclude_other_host(self):
        builder = runpy.run_path(str(ROOT / "scripts/package-c7.py"))
        how = data("docs/lookup/install.json")
        with tempfile.TemporaryDirectory() as td, redirect_stdout(io.StringIO()):
            target = Path(td) / "release"
            builder["pack"](target)
            self.assertEqual(len(list(target.iterdir())), 8)
            with self.assertRaises(FileExistsError):
                builder["pack"](target)
            for key, info in how["archives"].items():
                f = target / info["url"].rsplit("/", 1)[1]
                self.assertEqual(f.with_suffix(".zip.sha256").read_bytes(),
                                 (digest(f) + "  " + f.name + "\n").encode())
                with zipfile.ZipFile(f) as z:
                    self.assertIsNone(z.testzip())
                    prefix = {"flat_skill": "", "single_folder_skill": "omhc-c7/"}.get(
                        key, "skills/omhc-c7/")
                    self.assertEqual(("plugin.json" in z.namelist()), key == "openai_plugin")
                    self.assertEqual((".claude-plugin/plugin.json" in z.namelist()), key == "claude_plugin")
                    self.assertEqual(len(z.namelist()), 33 if key.endswith("_plugin") else 29)
                    for path, meta in data("docs/lookup/skill-manifest.json")["files"].items():
                        self.assertEqual(hashlib.sha256(z.read(prefix + path)).hexdigest(), meta["sha256"])


if __name__ == "__main__":
    unittest.main()
