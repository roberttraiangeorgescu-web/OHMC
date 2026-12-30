"""Read the public C7 package offline and reject damaged or mixed installations."""
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
C7 = ROOT / "reference-skills/omhc-c7"
CHECK = ROOT / "docs/lookup/verify_c7.py"
SPEC = importlib.util.spec_from_file_location("verify_c7", CHECK)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class Activation(unittest.TestCase):
    def test_all_works_and_routes(self):
        info, sources, indexes = MODULE.verify(C7)
        self.assertEqual(info["version"], "1.5.1")
        self.assertEqual((info["release_files_verified"], info["source_lines"],
                          info["source_bytes"]), (29, 82048, 6476204))
        self.assertEqual((info["operating_ranges"], info["indexed_blocks"],
                          info["named_passages"]), (24, 963, 80))
        routes = indexes["route"]
        profile = routes["master-profile"]
        a, b = profile["bytes"]
        data = sources["master"][a:b + 1]
        for n in range(1, 16):
            self.assertIn(f"### 35.6.N{n:02d} ".encode(), data)
        anchor = json.loads((C7 / "activation.json").read_bytes())
        self.assertIn("master-profile", anchor["conditional"]["distributed"])
        self.assertTrue({"native-resume", "native-handoff", "max-resume", "master-context"}
                        <= set(anchor["conditional"]["resume"]))
        for key, route in routes.items():
            first, last = route["lines"]
            self.assertLessEqual(last - first + 1, 200, key)
            line = sources[route["source"]].split(b"\n")[first - 1]
            self.assertTrue(line.startswith(b"#"), key)
        self.assertIn(anchor["prompts"]["en"], (C7 / "agents/openai.yaml").read_text("utf-8"))
        self.assertTrue(all(p in (C7 / "README.md").read_text("utf-8")
                            for p in anchor["prompts"].values()))
        self.assertTrue((C7 / anchor["guide"]).is_file())

    def test_a_listing_and_a_partial_collection_are_insufficient(self):
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp)
            shutil.copyfile(C7 / "SKILL.md", dst / "SKILL.md")
            with self.assertRaises(ValueError):
                MODULE.verify(dst)
            for name, *_ in MODULE.ORIGINALS.values():
                shutil.copyfile(C7 / name, dst / name)
            self.assertFalse(MODULE.verify(dst, sources_only=True)[0]["package_checked"])
            with self.assertRaises(ValueError):
                MODULE.verify(dst)
            for name, *_ in MODULE.ORIGINALS.values():
                path = dst / name
                original = path.read_bytes()
                for bad in (original[:-1], bytes([original[0] ^ 1]) + original[1:]):
                    path.write_bytes(bad)
                    with self.assertRaisesRegex(ValueError, "Unexpected bytes"):
                        MODULE.verify(dst, sources_only=True)
                path.write_bytes(original)

    def test_mixed_edition_or_untrusted_local_list(self):
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp) / "omhc-c7"
            shutil.copytree(C7, dst)
            for name in ("activation.json", "routes.json", "SKILL.md", "full.md", "agents/openai.yaml"):
                path = dst / name
                raw = path.read_bytes()
                path.write_bytes(raw + b" ")
                with self.assertRaisesRegex(ValueError, "Unexpected bytes"):
                    MODULE.verify(dst)
                path.write_bytes(raw)
            (dst / "SHA256SUMS.txt").write_text("0" * 64 + "  ../unrelated\n", encoding="ascii")
            with self.assertRaisesRegex(ValueError, "SHA256SUMS.txt"):
                MODULE.verify(dst)

    def test_selection_and_permission_are_distinct(self):
        manifest = json.loads((ROOT / "docs/lookup/skill-manifest.json").read_bytes())
        mode = manifest["full_mode"]
        codex = mode["codex"]
        self.assertEqual(codex["skill"], "omhc-c7")
        self.assertTrue(codex["prefer_one_visible_copy"])
        self.assertFalse(codex["guarantees_model_use"])
        self.assertEqual(mode["permission"], "none")
        self.assertFalse(mode["starts_workers"])
        self.assertIn("exact path", codex["on_multiple_matches"])
        self.assertIn("full.md", codex["on_context_gap"])
        text = (ROOT / "docs/full-mode.md").read_text(encoding="utf-8")
        headings = [s[3:].lower().replace(" ", "-") for s in text.splitlines() if s.startswith("## ")]
        self.assertIn(codex["guide"].split("#")[-1], headings)
        self.assertIn("pause", codex["intent"])

    def test_context_budget_and_complete_passages(self):
        _, sources, ix = MODULE.verify(C7)
        groups = ["startup", "resume", "artifact", "distributed", "change", "master-profile"]
        plan = MODULE.selection(ix, groups)
        keys = plan["routes"]
        self.assertTrue(plan["includes_startup"])
        self.assertGreater(plan["repeated_route_bytes_avoided"], 0)
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual(keys[:len(ix["startup"])], ix["startup"])
        self.assertTrue({"master-profile", "max-packet", "master-update"} <= set(keys))
        self.assertFalse(MODULE.selection(ix, ["change"])["includes_startup"])
        self.assertIn("max-research", MODULE.selection(ix, ["evaluation"])["routes"])
        raw = []
        for k in keys:
            row = ix["route"][k]
            a, b = row["bytes"]
            raw.append(sources[row["source"]][a:b + 1])
        self.assertEqual(sum(map(len, raw)), plan["source_bytes"])
        cmd = [sys.executable, "-B", str(CHECK), str(C7)]
        self.assertEqual(json.loads(subprocess.check_output(cmd + ["--plan", *groups])), plan)
        out = subprocess.check_output(cmd + ["--passages", *groups]).replace(b"\r\n", b"\n")
        for k, body in zip(keys, raw):
            self.assertIn(body, out)
            self.assertEqual(out.count(("--" + "- " + k + " ").encode()), 1)
        invalid = subprocess.run(cmd + ["--passages", "startup", "invented"], capture_output=True)
        self.assertEqual((invalid.returncode, invalid.stdout), (2, b""))

    def test_command_line_readback(self):
        def run(*args):
            return subprocess.run([sys.executable, "-B", str(CHECK), str(C7), *args],
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30)
        for args, raw in [(("--route", "master-update"), b"62.3 Retraction propagation"),
                          (("--topic", "test-profile"), b"35.6.N15"),
                          (("--read", "max", "55", "63"), b"OISTX/LLM-TEST/1")]:
            result = run(*args)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(raw, result.stdout)
        for args in [("--route", "unknown"), ("--read", "master", "0", "1"),
                     ("--read", "max", "22", "222"), ("--read", "atlas", "1783", "1784")]:
            result = run(*args)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, b"")


if __name__ == "__main__":
    unittest.main()
