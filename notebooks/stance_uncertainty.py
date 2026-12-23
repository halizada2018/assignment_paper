"""Conditional uncertainty for the paper. Run from any directory with Python."""
import csv
from collections import defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DRAWS = 10000
rng = np.random.default_rng(42)


def read(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write(name, rows):
    with (ROOT / "results/tables" / name).open("w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(rows)


splits = read("data/splits/stance_grouped.csv")
groups = {r["sample_id"]: r["group_id"] for r in splits}
folds = {r["sample_id"]: r["fold"] for r in splits}
random_folds = {r["sample_id"]: r["fold"] for r in read("data/splits/stance_random.csv")}
assert len(groups) == 1988 and len(set(groups.values())) == 526
models = ["tfidf_balanced", "parsbert", "ensemble"]
labels = ["agree", "disagree", "discuss", "unrelated"]
protocols = ["random", "grouped"]
pred = defaultdict(dict)
gold = {}
for row in read("results/metrics/held_out_decisions.csv"):
    if row["task"] != "stance" or row["model"] not in models:
        continue
    i, p, m = row["sample_id"], row["protocol"], row["model"]
    assert row["fold"] == (folds if p == "grouped" else random_folds)[i]
    assert gold.setdefault(i, row["label"]) == row["label"]
    assert i not in pred[p, m]
    pred[p, m][i] = row["guess"]
for p in protocols:
    for m in models:
        assert pred[p, m].keys() == groups.keys()

summary = [["comparison", "components", "estimate_pp", "lower_95", "upper_95"]]


def report(name, size, point, draws):
    assert np.isfinite(draws).all() and len(draws) == DRAWS
    summary.append([name, size, *np.round([point, *np.percentile(draws, [2.5, 97.5])], 5)])


def weights(size):
    # Resample complete components, using identical multiplicities for every comparison.
    for _ in range(DRAWS // 100):
        ix = rng.integers(size, size=(100, size))
        yield np.array([np.bincount(x, minlength=size) for x in ix], dtype=float)


idx = {g: j for j, g in enumerate(sorted(set(groups.values())))}
counts = np.zeros((len(idx), 2, 3, 5, 4, 2))
for i, g in groups.items():
    for a, p in enumerate(protocols):
        f = int((random_folds if a == 0 else folds)[i])
        for b, m in enumerate(models):
            y, h = labels.index(gold[i]), labels.index(pred[p, m][i])
            c = counts[idx[g], a, b, f]
            c[y, 1] += 1
            c[h, 1] += 1
            c[y, 0] += 2 * (y == h)


def fold_f1(w):
    t = (w @ counts.reshape(len(idx), -1)).reshape(-1, *counts.shape[1:])
    den = t[..., 1]
    return 100 * np.divide(t[..., 0], den, out=np.zeros_like(den), where=den > 0).mean(-1)


point = fold_f1(np.ones((1, len(idx))))[0]
for row in read("results/tables/model_comparison.csv"):
    if row["task"] == "stance" and row["model"] in models:
        a, b = protocols.index(row["protocol"]), models.index(row["model"])
        assert abs(point[a, b].mean() / 100 - float(row["macro_f1_mean"])) < 1e-10
write("stance_fold_check.csv", [["protocol", "fold", *models]] +
      [[p, f, *point[a, :, f]] for a, p in enumerate(protocols) for f in range(5)])
sample = np.concatenate([fold_f1(w) for w in weights(len(idx))])


def gaps(x):
    a = x.mean(-1)
    diff = a[..., 1] - a[..., 0]
    return [diff[..., 0], diff[..., 1], diff[..., 1] - diff[..., 0],
            a[..., 1, 2] - a[..., 1, 1]]


for name, v, dist in zip(["random P-W", "grouped P-W", "change in P-W", "grouped ensemble-P"],
                         gaps(point), gaps(sample)):
    report(name, len(idx), v, dist)

claims = defaultdict(list)
for r in read("data/processed/stance.csv"):
    assert r["label"] == gold[r["sample_id"]]
    claims[" ".join(r["text_a"].replace("\u200c", " ").split())].append(r["sample_id"])
subsets = defaultdict(list)
for ids in claims.values():
    assert len({groups[i] for i in ids}) == len({folds[i] for i in ids}) == 1
    pairs = [(i, j) for i, j in combinations(ids, 2) if gold[i] != gold[j]]
    relevant = [(i, j) for i, j in pairs if "unrelated" not in [gold[i], gold[j]]]

    def success(items):
        return np.array([100 * np.mean([all(pred["grouped", m][i] == gold[i] for i in pair)
                                        for pair in items]) for m in models[:2]])

    for name, items in [("all", pairs), ("relevant", relevant),
                        ("all on matched claims", pairs if relevant else [])]:
        if items:
            subsets[name].append((groups[ids[0]], len(items), success(items)))
pair_table = [["subset", "claims", "pairs", *models[:2], "P_wins", "W_wins", "ties"]]
for name, records in subsets.items():
    vals = np.stack([v for _, _, v in records])
    delta = vals[:, 1] - vals[:, 0]
    pair_table.append([name, len(records), sum(k for _, k, _ in records), *vals.mean(0),
                       (delta > 0).sum(), (delta < 0).sum(), (delta == 0).sum()])
assert subsets["relevant"] and [r[0] for r in subsets["relevant"]] == [r[0] for r in subsets["all on matched claims"]]
for name in ["all", "relevant"]:
    records = subsets[name]
    gs = sorted({g for g, _, _ in records})
    sums = np.zeros((len(gs), 3))
    for j, (g, _, v) in enumerate(records):
        u = subsets["all on matched claims"][j][2] if name == "relevant" else v
        sums[gs.index(g)] += [1, v[1]-v[0], u[1]-u[0]]
    boot = np.concatenate([w @ sums for w in weights(len(gs))])
    d = boot[:, 1:] / boot[:, :1]
    v = sums.sum(0)[1:] / len(records)
    report(name + " pairs P-W", len(gs), v[0], d[:, 0])
    if name == "relevant":
        report("matched all pairs P-W", len(gs), v[1], d[:, 1])
        report("matched change in P-W", len(gs), v[0]-v[1], d[:, 0]-d[:, 1])
write("stance_matched_claims.csv", pair_table)
write("stance_bootstrap.csv", summary)

# Plot contrasts on their respective scales. The numeric labels use unrounded inputs.
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 1, figsize=(8.3, 4.0), height_ratios=[2, 3])
for ax, title, indices, labels in [
    (axes[0], "A   Mean fold macro-F1", [1, 2], ["Random split", "Grouped split"]),
    (axes[1], "B   Mean joint success per claim", [5, 7, 6],
     ["All pairs, 436 claims", "All pairs, 149 claims", "Relevant pairs, same 149"])]:
    ax.axvline(0, color="#444444", ls="--", lw=1)
    ax.set_title(title, loc="left", fontsize=11, weight="bold", pad=6)
    for j, k in enumerate(indices):
        _, _, x, low, high = summary[k]
        color = "#32618c" if k in [1, 2] else "#006a62"
        ax.errorbar(x, j, xerr=[[x-low], [high-x]], fmt="o", capsize=4, lw=2, color=color)
        ax.text(23, j, f"{x:+.2f}  [{low:.2f}, {high:.2f}]", va="center", fontsize=9)
    ax.set_xlim(-11, 39)
    ax.set_ylim(len(indices)-0.5, -0.5)
    ax.set_xticks(range(-10, 21, 5))
    ax.set_yticks(range(len(labels)), labels)
    ax.tick_params(length=0, labelsize=9)
    ax.grid(axis="x", alpha=.17)
    ax.spines[:].set_visible(False)
axes[1].set_xlabel("ParsBERT minus weighted TF-IDF (percentage points)", fontsize=10)
fig.subplots_adjust(left=.235, right=.99, bottom=.14, top=.91, hspace=.7)
fig.savefig(ROOT / "results/figures/stance_uncertainty.png", dpi=240, bbox_inches="tight")
plt.close(fig)

# Count direct claim exposure separately from transitive links via article bodies.
audit = [["protocol", "rows", "claim_exposed", "component_exposed", "component_only"]]
for p, mapping in zip(protocols, [random_folds, folds]):
    direct = {i for ids in claims.values() if len({mapping[i] for i in ids}) > 1 for i in ids}
    by_group = defaultdict(set)
    for i, g in groups.items():
        by_group[g].add(mapping[i])
    linked = {i for i in groups if len(by_group[groups[i]]) > 1}
    assert direct <= linked
    assert len(linked) == (1925 if p == "random" else 0)
    audit.append([p, len(mapping), len(direct), len(linked), len(linked - direct)])
write("stance_claim_exposure.csv", audit)

