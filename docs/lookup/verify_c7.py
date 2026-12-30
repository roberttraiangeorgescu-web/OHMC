"""Verify or read a local OMHC C7 v1.5.1 release. Python 3.10+, standard library.

Pass the directory containing SKILL.md. The optional --sources-only check
needs just the four original works. No downloads, writes, imports from the
target, host activation, model calls or claim of behavioral correctness.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

VERSION = "1.5.1"
EDITION = "OMHC-COMPLETE-2026-10-09-C7"
SUMS = "e85a46fe188fd52ec1dc104881f06841d08c14e044f9f53747f7d888a98bf4d5"
REFERENCE = "3ab509c051ea24f92ce30748e18a1f167048d422fa9a8adc5c2c481ff9c77b85"
# Independently pinned originals also allow checking a four-file reading pack.
ORIGINALS = {
    "master": ("OMHC_COMPLETE_INTEGRATED_MASTER.md", 6105617, 79475,
               "35fb945a0e4104a400c8de7fbc5723496557a30fd9bbe42d869c79e170984b5c"),
    "native": ("OMHC_LLM_NATIVE_BOOTSTRAP.md", 29133, 441,
               "8ad2ad896dd7e623a2b474de89ecdfc706319221acc36ccd930815048f8e64bf"),
    "max": ("OMHC_MAX_FRONTIER_RUNTIME_BOOTSTRAP_v2_2_0_C7.md", 53724, 349,
               "08544c2face6bb9e9115083861710facb8bf89f97aa65e37fd447d1e1076f199"),
    "atlas": ("OMHC_Metaatlas_V31_C7_Reconciled_2026-10-29.md", 287730, 1783,
               "b94d2bd6b5566f6d361d06dfa2153e5cef4b8f160ce3a953ad87f13f3e071a6f"),
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def read_one(root, name, pin, maximum):
    path = root / name
    require(path.is_file() and not path.is_symlink() and path.resolve() == path,
            "Missing or redirected file " + name)
    with path.open("rb") as stream:
        raw = stream.read(maximum + 1)
    require(len(raw) <= maximum and digest(raw) == pin, "Unexpected bytes in " + name)
    return raw


def verify(folder, sources_only=False):
    """Return a summary and the exact verified bytes used for indexed reads."""
    root = Path(folder).resolve(strict=True)
    require(root.is_dir(), "Provide the directory containing the skill")
    sources, positions, paths = {}, {}, {}
    for key, (name, size, count, pin) in ORIGINALS.items():
        raw = read_one(root, name, pin, size)
        raw.decode("utf-8-sig")
        offsets = [0]
        for line in raw.splitlines(keepends=True):
            offsets.append(offsets[-1] + len(line))
        require(len(raw) == size and len(offsets) == count + 1, "Size or lines for " + key)
        sources[key], positions[key], paths[name] = raw, offsets, key

    info = dict(edition=EDITION, matching_sources=list(sources),
                source_bytes=sum(map(len, sources.values())),
                source_lines=sum(len(x) - 1 for x in positions.values()),
                scope="four original works only", package_checked=False,
                meaning="Byte identity for named files only. No authorship, activation or efficacy claim.")
    if sources_only:
        return info, sources, {}

    # Never open paths supplied by an unverified manifest.
    manifest = read_one(root, "SHA256SUMS.txt", SUMS, 16384)
    pairs = [line.split("  ", 1) for line in manifest.decode("utf-8").splitlines()]
    pins = {name: pin for pin, name in pairs}
    require(len(pins) == len(pairs) == 28 and pins["reference.json"] == REFERENCE,
            "Unknown package manifest")
    data = {}
    for name, pin in pins.items():
        if name in paths:
            require(pin == ORIGINALS[paths[name]][3], "Source pin for " + name)
        else:
            data[name] = read_one(root, name, pin, 1_000_000)
    ref = json.loads(data["reference.json"])
    routes = json.loads(data["routes.json"])
    act = json.loads(data["activation.json"])
    names = {k: v[0] for k, v in ORIGINALS.items()}
    require(routes["version"] == act["version"] == VERSION and
            ref["edition"] == routes["edition"] == act["edition"] == EDITION and
            routes["sources"] == act["works"] == names and
            act["reference_sha256"] == REFERENCE, "Mixed editions")
    require({d["key"]: (d["path"], d["bytes"], d["lines"], d["sha256"])
             for d in ref["documents"]} == ORIGINALS, "Inconsistent originals")

    def check_range(row):
        key = row["source"]
        a, b = row["lines"]
        i, j = row["bytes"]
        off = positions[key]
        require(1 <= a <= b < len(off) and (i, j + 1) == (off[a - 1], off[b]),
                "Line and byte bounds for " + key)
        require(digest(sources[key][i:j + 1]) == row["sha256"], "Range for " + key)

    cursor = dict.fromkeys(sources, 0)
    blocks = [json.loads(row) for row in data["blocks.jsonl"].splitlines()]
    for row in blocks:
        check_range(row)
        key = row["source"]
        require(row["bytes"][0] == cursor[key], "Gap or overlap for " + key)
        cursor[key] = row["bytes"][1] + 1
    require(len(blocks) == 963 and all(cursor[k] == len(v) for k, v in sources.items()),
            "Incomplete block coverage")
    indexes = {}
    for kind, entries, count in (("topic", routes["topics"], 80), ("route", act["ranges"], 24)):
        indexes[kind] = {row["id"]: row for row in entries}
        require(len(indexes[kind]) == len(entries) == count, "Unexpected " + kind + " index")
        for row in entries:
            check_range(row)
    for group in [act["full_start"], *act["conditional"].values()]:
        require(group and set(group) <= set(indexes["route"]), "Broken operating route")
    require({indexes["route"][k]["source"] for k in act["full_start"]} == set(sources),
            "Incomplete full mode map")
    require(act["invocation"]["default_on_user_request"] == "full" and
            not act["invocation"]["installation_activates"] and
            not act["invocation"]["grants_authority"], "Invalid invocation contract")
    indexes["startup"] = act["full_start"]
    indexes["groups"] = {"startup": act["full_start"], **act["conditional"]}
    info.update(version=VERSION, release_files_verified=len(pins) + 1,
                scope="All named release files. Unlisted local files are outside this check.",
                package_checked=True, indexed_blocks=len(blocks), named_passages=80, operating_ranges=24)
    return info, sources, indexes


def selection(indexes, requested):
    """Deduplicate route IDs in order, never truncate a passage or supply authority."""
    routes = indexes["route"]
    groups = indexes["groups"]
    expanded = []
    for token in requested:
        require(token in groups or token in routes,
                "Unknown group or route. Groups include " + ", ".join(groups))
        expanded.extend(groups.get(token, [token]))
    ids = list(dict.fromkeys(expanded))
    def size(k):
        start, end = routes[k]["bytes"]
        return end - start + 1
    total = sum(size(k) for k in ids)
    return dict(routes=ids, source_bytes=total,
                repeated_route_bytes_avoided=sum(size(k) for k in expanded) - total,
                includes_startup=set(indexes["startup"]) <= set(ids),
                meaning="Verified raw range lengths only. Excludes display headings and model overhead.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Local folder with the adopted files")
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--startup", action="store_true",
                         help="Read the verified first-use passages from all four works in order")
    options.add_argument("--plan", nargs="+", metavar="GROUP_OR_ROUTE",
                         help="Show verified byte lengths for selected groups and routes")
    options.add_argument("--passages", nargs="+", metavar="GROUP_OR_ROUTE",
                         help="Read complete verified passages, once per selected route ID")
    options.add_argument("--sources-only", action="store_true", help="Check just the four original works")
    options.add_argument("--read", nargs=3, metavar=("SOURCE", "FIRST", "LAST"))
    options.add_argument("--topic", metavar="ID", help="Read a topical passage")
    options.add_argument("--route", metavar="ID", help="Read an operating passage")
    options.add_argument("--list", choices=("topic", "route"))
    args = parser.parse_args()
    info, sources, indexes = verify(args.folder, args.sources_only)
    if args.plan:
        print(json.dumps(selection(indexes, args.plan), indent=2))
    elif args.startup or args.passages:
        plan = selection(indexes, args.passages or ["startup"])
        for key in plan["routes"]:
            row = indexes["route"][key]
            name = row["source"]
            i, j = row["bytes"]
            print("---", key, ORIGINALS[name][0], *row["lines"], "---")
            print(sources[name][i:j + 1].decode("utf-8"))
    elif args.list:
        for key, row in indexes[args.list].items():
            print(key, row["source"], *row["lines"], row.get("question", ""))
    elif args.topic is not None or args.route is not None or args.read:
        if args.read:
            name, a, b = args.read
            a, b = int(a), int(b)
        else:
            kind = "route" if args.route is not None else "topic"
            row = indexes[kind].get(getattr(args, kind))
            require(row is not None, "Unknown ID. See --list " + kind)
            name, (a, b) = row["source"], row["lines"]
        require(name in sources, "Choose master, native, max or atlas")
        lines = sources[name].splitlines()
        require(1 <= a <= b <= len(lines) and b - a < 200, "Use 1 to 200 existing lines")
        print(name, ORIGINALS[name][0], a, b)
        for i in range(a, b + 1):
            print(i, lines[i - 1].decode("utf-8"))
    else:
        print(json.dumps(info, indent=2))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        main()
    except (OSError, ValueError, KeyError, IndexError, RuntimeError) as exc:
        print("Unable to verify or read OMHC C7 v" + VERSION + ". " + str(exc), file=sys.stderr)
        sys.exit(2)
