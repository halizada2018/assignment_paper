"""Reproduce manuscript diagnostics from the saved outer-test decisions."""
from collections import defaultdict, Counter
from itertools import combinations
from pathlib import Path
from statistics import mean
import csv

root = Path(__file__).resolve().parents[1]

def read(path):
    with (root / path).open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))

def save(name, rows):
    with (root / "results/tables" / name).open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out)
        writer.writerows(rows)

claims = defaultdict(list)
for row in read("data/processed/stance.csv"):
    claims[" ".join(row["text_a"].replace("\u200c", " ").split())].append(row["sample_id"])
assert len(claims) == 532
models = ["tfidf_balanced", "parsbert", "cnn_bilstm", "ensemble"]
decisions = defaultdict(dict)
for r in read("results/metrics/held_out_decisions.csv"):
    d = decisions[r["task"], r["protocol"], r["model"]]
    assert r["sample_id"] not in d
    d[r["sample_id"]] = r

changes = [["task", "model", "both_correct", "random_only", "grouped_only", "both_wrong"]]
for task in ["fake_news", "stance"]:
    for m in models:
        a, b = (decisions[task, p, m] for p in ["random", "grouped"])
        assert a.keys() == b.keys() and len(a) == (2999 if task == "fake_news" else 1988)
        counts = Counter()
        for i in a:
            gold = a[i]["label"]
            assert gold == b[i]["label"]
            counts[a[i]["guess"] == gold, b[i]["guess"] == gold] += 1
        changes.append([task, m] + [counts[x, y] for x in (True, False) for y in (True, False)])
save("protocol_transitions.csv", changes)

scores = defaultdict(lambda: defaultdict(list))
for claim, ids in claims.items():
    for i, j in combinations(ids, 2):
        correct = []
        for m in models:
            d = decisions["stance", "grouped", m]
            assert d[i]["fold"] == d[j]["fold"]
            labels = tuple(sorted([d[i]["label"], d[j]["label"]]))
            correct.append(all(d[k]["label"] == d[k]["guess"] for k in (i, j)))
        if labels[0] != labels[1]:
            for key in [labels, ("all", "different")]:
                scores[key][claim].append(correct)
            if "unrelated" not in labels:
                scores["related", "only"][claim].append(correct)
rows = [["first", "second", "claims", "pairs"] + models]
for labels, groups in sorted(scores.items()):
    values = [mean(mean(pair[k] for pair in pairs) for pairs in groups.values())
              for k in range(len(models))]
    if labels[0] == "all":
        for r in read("results/tables/stance_pair_scores.csv"):
            if r["subset"] == "all_different" and r["model"] in models:
                assert abs(values[models.index(r["model"])] - float(r["both_correct_mean"])) < 1e-10
    rows.append([*labels, len(groups), sum(map(len, groups.values())), *values])
save("stance_pair_breakdown.csv", rows)
