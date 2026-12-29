"""Three deterministic project handoff experiments on invented records."""

from collections import Counter
from itertools import permutations


def revisions():
    # The approved export format is JSON. Revision numbers are authoritative.
    records = [(1, "TXT"), (2, "CSV"), (3, "JSON")]
    orders = list(permutations(records))
    last = sum(order[-1][1] != "JSON" for order in orders)
    latest = sum(max(order, key=lambda row: row[0])[1] != "JSON" for order in orders)
    return f"R01 errors: arrival={last}/{len(orders)} revision={latest}/{len(orders)}"


def scope():
    # Each tuple is (project, setting, local revision, value).
    records = [
        ("fern", "format", 2, "JSON"), ("fern", "theme", 1, "light"),
        ("reed", "format", 3, "XML"), ("reed", "theme", 4, "dark"),
    ]
    expected = {"format": "JSON", "theme": "light"}

    def errors(scoped):
        wrong = 0
        for key, answer in expected.items():
            eligible = [r for r in records if r[1] == key and (not scoped or r[0] == "fern")]
            wrong += max(eligible, key=lambda row: row[2])[3] != answer
        return wrong

    return f"S01 errors: global={errors(False)}/2 scoped={errors(True)}/2"


def echoes():
    # Each source has one immutable value. Replays preserve its label.
    rows = [("draft", "CSV")] * 3 + [("spec", "JSON"), ("check", "JSON")]
    raw = Counter(value for _, value in rows)
    unique = Counter(dict(rows).values())
    return f"E01 votes CSV/JSON: raw={raw['CSV']}/{raw['JSON']} unique={unique['CSV']}/{unique['JSON']}"


if __name__ == "__main__":
    for experiment, expected in [
        (revisions, "R01 errors: arrival=4/6 revision=0/6"),
        (scope, "S01 errors: global=2/2 scoped=0/2"),
        (echoes, "E01 votes CSV/JSON: raw=3/2 unique=1/2"),
    ]:
        result = experiment()
        if result != expected:
            raise SystemExit(f"Expected {expected}, observed {result}")
        print(result)
