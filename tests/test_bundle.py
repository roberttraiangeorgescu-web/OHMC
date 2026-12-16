"""Verify the independently runnable bundle without installing or publishing it."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/build-bundle.py"


class Distribution(unittest.TestCase):
    def test_artifact_and_registry_record(self):
        index = json.loads((ROOT / "agent-index.json").read_bytes())
        descriptor = json.loads((ROOT / "server.json").read_bytes())
        self.assertEqual(descriptor["name"], "io.github.roberttraiangeorgescu-web/omhc-field-test")
        self.assertEqual(descriptor["repository"]["url"], index["repository"])
        self.assertEqual(descriptor["version"], index["version"])
        artifact, = descriptor["packages"]
        name = f"omhc-field-test-{index['version']}.mcpb"
        url = f"{index['repository']}/releases/download/v{index['version']}/{name}"
        self.assertEqual(artifact["registryType"], "mcpb")
        self.assertEqual(artifact["identifier"], url)
        self.assertEqual(artifact["transport"], {"type": "stdio"})
        self.assertNotIn("remotes", descriptor)
        linked, = [f for f in index["distribution"]["assets"] if f["name"] == name]
        self.assertEqual(linked["url"], url)
        self.assertEqual(linked["sha256"], artifact["fileSha256"])
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for _ in range(2):
                subprocess.run([sys.executable, "-B", SCRIPT, "--out", out], check=True,
                               stdout=subprocess.PIPE, timeout=30)
            bundle = out / name
            self.assertEqual(hashlib.sha256(bundle.read_bytes()).hexdigest(), artifact["fileSha256"])
            expected = {"omhc.mjs", "core/decisions.mjs", "core/rpc.mjs"}
            expected |= {"examples/" + key + ".json" for key in ("choose", "coordinate", "resume", "window")}
            with zipfile.ZipFile(bundle) as z:
                self.assertIsNone(z.testzip())
                self.assertCountEqual(z.namelist(), {"manifest.json", "LICENSE", "README.md"} |
                                      {"server/" + path for path in expected})
                for path in expected:
                    self.assertEqual(z.read("server/" + path), (ROOT / path).read_bytes())
                self.assertEqual(z.read("LICENSE"), (ROOT / "LICENSE").read_bytes())
                manifest = json.loads(z.read("manifest.json"))
                self.assertEqual(manifest["version"], index["version"])
                self.assertEqual(manifest["server"], {
                    "type": "node", "entry_point": "server/omhc.mjs",
                    "mcp_config": {"command": "node", "args": ["$" + "{__dirname}/server/omhc.mjs", "mcp"]}
                })
                self.assertEqual(manifest["tools"], [
                    {k: row[k] for k in ("name", "description")} for row in index["localTools"]["tools"]
                ])

    def test_builder_preserves_different_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "omhc-field-test-0.3.3.mcpb"
            target.write_bytes(b"existing")
            result = subprocess.run([sys.executable, "-B", SCRIPT, "--out", tmp],
                                    capture_output=True, timeout=30)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"existing file differs", result.stderr)
            self.assertEqual(target.read_bytes(), b"existing")
