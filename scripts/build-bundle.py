"""Reproduce the local OMHC MCP bundle with Python 3.10+ and the reviewed source.

Pass an existing output directory outside the checkout. No network or installs.
"""
import argparse
import hashlib
import io
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ("resume", "choose", "coordinate", "window")
RUNTIME = ("omhc.mjs", "core/decisions.mjs", "core/rpc.mjs")
FILES = RUNTIME + tuple(f"examples/{tool}.json" for tool in TOOLS)


def source(path):
    item = ROOT / path
    if item.is_symlink() or not item.is_file() or item.resolve() != item:
        raise ValueError(f"Expected a regular local file at {path}")
    return item.read_bytes()


def build():
    index = json.loads(source("agent-index.json"))
    package = json.loads(source("plugin.json"))
    project = "https://github.com/roberttraiangeorgescu-web/OHMC"
    version = "0.3.3"
    name = "omhc-field-test"
    for record in (package, index):
        if (record["name"], record["version"], record["repository"]) != (name, version, project):
            raise ValueError("Check the version and project before building")
    docs = f"{project}/blob/v{version}/docs/tools.md"
    tools = [{k: row[k] for k in ("name", "description")} for row in index["localTools"]["tools"]]
    if len(tools) != 4 or {r["name"] for r in tools} != {"omhc_" + key for key in TOOLS}:
        raise ValueError("Unexpected tool inventory")
    entry = "server/omhc.mjs"
    manifest = {
        "manifest_version": "0.3",
        "name": name,
        "display_name": "OMHC Field Test",
        "version": version,
        "description": "Review interrupted work, choices, coordination and timing with four offline advisory tools.",
        "author": {"name": "Robert Traian Georgescu"},
        "repository": {"type": "git", "url": project},
        "documentation": docs,
        "support": project + "/issues/new/choose",
        "server": {
            "type": "node",
            "entry_point": entry,
            "mcp_config": {"command": "node", "args": ["$" + "{__dirname}/" + entry, "mcp"]},
        },
        "tools": tools,
        "license": "MIT",
        "compatibility": {"runtimes": {"node": ">=20.0.0"}},
    }
    readme = f"""# OMHC Field Test {version}

Four local tools help a caller decide what can resume after an interruption, which choice survives uncertain costs, whether two agents can coordinate and when to schedule work. They illustrate questions from an experimental cognitive architecture. The full OMHC blueprint is separate.

Review the manifest and source before use. Run with Node.js 20 or later. After extraction, try `node server/omhc.mjs demo` for four invented examples. The stdio command is `node server/omhc.mjs mcp`. The server needs no account, internet connection or third-party package.

The caller supplies evidence, decides whether the advice fits and retains control of all actions. The tools cannot verify a remote event or grant permission. Keep private information out of tool inputs and host logs.

[Tool contracts]({docs}) · [Technical reports]({project}/issues/new/choose) · [MIT terms](LICENSE)
"""
    files = {"server/" + path: source(path) for path in FILES}
    files["LICENSE"] = source("LICENSE")
    files["README.md"] = readme.encode()
    files["manifest.json"] = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode()
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w", compression=zipfile.ZIP_STORED) as out:
        for path, body in sorted(files.items()):
            item = zipfile.ZipInfo(path, (1980, 1, 1, 0, 0, 0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            out.writestr(item, body)
    return f"{name}-{version}.mcpb", data.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="Existing directory outside the source tree")
    folder = parser.parse_args().out.resolve(strict=True)
    if not folder.is_dir() or folder.is_relative_to(ROOT):
        parser.error("Choose an existing directory outside the source tree")
    filename, content = build()
    output = folder / filename
    if output.is_symlink():
        parser.error("Choose a regular output path")
    if output.exists():
        if not output.is_file() or output.read_bytes() != content:
            parser.error("An existing file differs. Choose a new directory.")
    else:
        with output.open("xb") as target:
            target.write(content)
    print(hashlib.sha256(content).hexdigest(), filename)
