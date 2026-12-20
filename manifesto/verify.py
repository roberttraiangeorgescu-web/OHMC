"""Recalculate the confirmation table and the six sampled inventories per trial."""
import csv
import itertools
from collections import Counter
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


arms = ("native", "acl")
orders = {"kept": ("main", "follow", "other"), "before": ("other",), "after": ("main", "other")}
stages = ("queued", "after-1", "after-2", "after-3", "after-4", "closed")
slots = ("main", "follow", "other")
expected_keys = set(itertools.product(range(1, 13), arms, orders, stages, slots))
seen = set()
planned = {}
table = Counter()
with Path(__file__).with_name("confirmation.csv").open(encoding="ascii", newline="") as f:
    for row in csv.DictReader(f):
        block, arm, case, stage, slot = (int(row["block"]), row["controller"], row["consent"], row["observation"], row["file"])
        key = (block, arm, case, stage, slot)
        check(key in expected_keys and key not in seen, "Unexpected or repeated observation")
        seen.add(key)
        payload = bytes.fromhex(row["planned_hex"])
        check(planned.setdefault((block, slot), payload) == payload, "Mismatch between matched payloads")
        arrived = row["observed_hex_or_absent"] != "absent"
        check(arrived == (slot in orders[case][:stages.index(stage)]), "Unexpected destination state")
        if arrived:
            check(bytes.fromhex(row["observed_hex_or_absent"]) == payload, "Wrong payload")
            if stage == "closed":
                table[arm, case, slot] += 1
check(seen == expected_keys, "Missing observations")
print("72 trials, 432 inventories, 1296 file observations. Counts per 12 trials at closure:")
print("controller   consent   first   follow-up   unrelated")
for arm, case in itertools.product(arms, orders):
    print(arm, case, *(table[arm, case, slot] for slot in slots), sep="\t")
