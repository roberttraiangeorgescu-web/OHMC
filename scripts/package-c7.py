"""Rebuild the four C7 distribution archives offline from a clean source release."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import runpy
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/omhc-c7"
PLUGIN = ROOT / "plugins/omhc-c7"
SHELL = {"LICENSE", "README.md", "plugin.json", ".claude-plugin/plugin.json", "assets/omhc.png"}


def inventory(base):
    result = {}
    for p in base.rglob("*"):
        if p.is_symlink() or getattr(p, "is_junction", lambda: False)():
            raise ValueError(f"Refusing a linked entry in {base}")
        if p.is_file():
            result[p.relative_to(base).as_posix()] = p.read_bytes()
    return result


def release_sets():
    verify = runpy.run_path(str(ROOT / "docs/lookup/verify_c7.py"))["verify"]
    info, _, _ = verify(SKILL)
    files = inventory(SKILL)
    manifest = json.loads((ROOT / "docs/lookup/skill-manifest.json").read_bytes())
    observed = {k: {"bytes": len(v), "sha256": sha256(v).hexdigest()} for k, v in files.items()}
    if observed != manifest["files"] or manifest["version"] != info["version"]:
        raise ValueError("Unexpected or changed C7 files")
    if files != inventory(ROOT / "reference-skills/omhc-c7"):
        raise ValueError("C7 compatibility folder differs")
    plugin = inventory(PLUGIN)
    embedded = {"skills/omhc-c7/" + k: v for k, v in files.items()}
    if set(plugin) != SHELL | set(embedded) or plugin["LICENSE"] != files["LICENSE"]:
        raise ValueError("Unexpected plugin file set or license")
    if any(plugin[k] != b for k, b in embedded.items()):
        raise ValueError("Bundled plugin skill differs")
    for path in ("plugin.json", ".claude-plugin/plugin.json"):
        doc = json.loads(plugin[path])
        if doc["name"] != "omhc-c7" or doc["version"] != info["version"]:
            raise ValueError("Mixed plugin versions")
    return "omhc-c7-" + info["version"], {
        "": files,
        "-claude": {"omhc-c7/" + k: b for k, b in files.items()},
        "-openai-plugin": {k: b for k, b in plugin.items() if k != ".claude-plugin/plugin.json"},
        "-claude-plugin": {k: b for k, b in plugin.items() if k != "plugin.json"},
    }


def pack(folder):
    folder = folder.resolve()
    if folder.is_relative_to(ROOT):
        raise ValueError("Choose a new directory outside the checkout")
    prefix, sets = release_sets()
    folder.mkdir(exist_ok=False)
    for suffix, items in sets.items():
        path = folder / (prefix + suffix + ".zip")
        with zipfile.ZipFile(path, "x") as z:
            for name, body in sorted(items.items()):
                entry = zipfile.ZipInfo(name, (2026, 12, 26, 0, 0, 0))
                entry.external_attr = 0o100644 << 16
                entry.create_system = 3
                z.writestr(entry, body, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
        with zipfile.ZipFile(path) as z:
            if z.namelist() != sorted(items) or any(z.read(k) != b for k, b in items.items()):
                raise ValueError("Archive differs from reviewed sources")
        line = sha256(path.read_bytes()).hexdigest() + "  " + path.name + "\n"
        path.with_suffix(".zip.sha256").write_bytes(line.encode("ascii"))
        print(line, end="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    pack(parser.parse_args().directory)
