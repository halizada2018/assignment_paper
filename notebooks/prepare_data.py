"""Day 1 corpus audit. No fitted audit features are used for prediction."""
from pathlib import Path
from itertools import combinations
import re
import unicodedata
import hashlib

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "data/audit"
OUT = ROOT / "data/processed"
SPLITS = ROOT / "data/splits"
NEWS = ROOT / "Dataset/archive/Data"
STANCE, = (ROOT / "Dataset/PersianStanceDetection-main").rglob("ArticleToClaim.csv")
FILES = {"fake_news": NEWS/"train.csv", "fake_news_unlabeled": NEWS/"test.csv", "stance": STANCE}
TR = str.maketrans({"ي": "ی", "ك": "ک"})


def normalize(s):
    return " ".join(unicodedata.normalize("NFKC", s).translate(TR).split())


def key(s):
    return " ".join(s.replace("\u200c", " ").split())


def prepare(task):
    raw = pd.read_csv(FILES[task], dtype=str, keep_default_na=False)
    stance = task == "stance"
    fields = ["claim", "body"] if stance else ["headline", "content"]
    df = raw[fields].copy()
    df.columns = ["text_a", "text_b"]
    for field in df:
        df[field] = df[field].map(normalize)
    df.insert(0, "sample_id", [f"{task}-{i:05d}" for i in df.index])
    repairs = []
    if not stance:
        for i, row in df.iterrows():
            a, b = row.text_a, row.text_b
            if a.lower() == "headline":
                a, b = re.split(r"&|\s+content:\s*", b, maxsplit=1, flags=re.I)
                if not 5 <= len(a) <= 140:
                    raise ValueError(row.sample_id)
                repairs.append((row.sample_id, "recover_embedded_headline"))
            elif re.match(r"^headline:", a, re.I):
                a = re.sub(r"^headline:\s*", "", a, flags=re.I)
                repairs.append((row.sample_id, "strip_field_prefix"))
            df.loc[i, ["text_a", "text_b"]] = a.strip(), b.strip()
    if stance:
        df["label"] = raw.Stance.str.strip().str.lower()
        assert set(df.label) == {"agree", "disagree", "discuss", "unrelated"}
    elif task == "fake_news":
        df["label"] = raw.label.map(normalize).map({"درست": "true", "نادرست": "false"})
    assert not df.isna().any().any()
    assert df.text_a.map(key).ne("").all() and df.text_b.map(key).ne("").all()
    return df, repairs


def scan(df):
    # Corpus-level audit only. Limit intermediate memory to 128 query rows.
    bodies = df.text_b.map(key)
    matrix = TfidfVectorizer(analyzer="char", ngram_range=(4, 5)).fit_transform(bodies)
    def trigrams(body):
        tokens = body.split()
        return set(zip(tokens, tokens[1:], tokens[2:]))
    grams = bodies.map(trigrams)
    pairs = []
    for start in range(0, len(df), 128):
        scores = (matrix[start:start+128] @ matrix.T).tocoo()
        for k in (scores.data >= .85).nonzero()[0]:
            i, j = start + scores.row[k], scores.col[k]
            if i >= j or bodies[i] == bodies[j]:
                continue
            overlap = len(grams[i] & grams[j]) / max(1, min(len(grams[i]), len(grams[j])))
            left, right = df.sample_id[i], df.sample_id[j]
            # Long runs of hyphens dominate these unrelated Persian articles.
            separator = {left, right} <= {"stance-00051", "stance-01831", "stance-01960"}
            if separator and overlap < .01:
                decision = "reject_separator_artifact"
            elif overlap >= .50:
                decision = "group_shared_passages"
            else:
                raise ValueError(f"Review new borderline candidate {left}, {right}")
            pairs.append((left, right, scores.data[k], overlap, decision,
                          key(df.text_a[i]) == key(df.text_a[j]), df.label[i] != df.label[j]))
    return pd.DataFrame(pairs, columns=["left_id", "right_id", "cosine", "trigram_containment",
                        "decision", "same_first_field", "different_labels"]).sort_values(["left_id", "right_id"])


def review(task, df):
    a, b = df.text_a.map(key), df.text_b.map(key)
    pairs = scan(df)
    pairs.to_csv(AUDIT/f"{task}_candidates.csv", index=False)
    links = pairs.loc[pairs.decision.eq("group_shared_passages"), ["left_id", "right_id"]]
    path = "reviewed_article_pairs.csv" if task == "fake_news" else "reviewed_stance_pairs.csv"
    links.to_csv(SPLITS/path, index=False)
    parent = {s: s for s in df.sample_id}

    def root(s):
        while parent[s] != s:
            parent[s] = parent[parent[s]]
            s = parent[s]
        return s

    def join(i, j):
        x, y = sorted((root(i), root(j)))
        parent[y] = x

    for i, j in links.itertuples(index=False, name=None):
        join(i, j)
    for field in ([a, b] if task == "stance" else [b]):
        for _, ids in df.sample_id.groupby(field):
            for s in ids.iloc[1:]:
                join(ids.iloc[0], s)
    log = df[["sample_id", "label"]].copy()
    log["body_id"] = df.sample_id.groupby(b).transform("first")
    log["body_count"] = b.groupby(b).transform("size")
    log["mixed_body_labels"] = df.label.groupby(b).transform("nunique").gt(1)
    log["input_id"] = df.sample_id.groupby([a, b]).transform("first")
    log["action"] = "keep"
    log.loc[log.input_id.ne(log.sample_id), "action"] = "drop_repeated_input"
    conflict = df.label.groupby([a, b]).transform("nunique").gt(1)
    log.loc[conflict, "action"] = "exclude_conflicting_input"
    keep = log.action.eq("keep")
    # Preserve transitive connections, even through removed copies.
    log["group_id"] = df.sample_id.map(root)
    log.to_csv(AUDIT/f"{task}_rows.csv", index=False)
    out = df[keep].copy()
    assert not out.assign(a=a, b=b).duplicated(["a", "b"]).any()
    out.to_csv(OUT/f"{task}.csv", index=False)
    log.loc[keep, ["sample_id", "group_id"]].to_csv(SPLITS/f"{task}_groups.csv", index=False)
    print(task, log.action.value_counts().to_dict(), out.label.value_counts().to_dict())
    print("Candidate decisions", pairs.decision.value_counts().to_dict())
    print("Mixed exact bodies", log.loc[log.mixed_body_labels, "sample_id"].tolist())
    print("Groups", log.loc[keep, "group_id"].nunique())
    if task == "stance":
        counts = []
        for _, rows in out.groupby(a[keep]):
            contrasts = [set(p) for p in combinations(rows.label, 2) if p[0] != p[1]]
            counts.append((len(contrasts), contrasts.count({"agree", "disagree"})))
        counts = pd.DataFrame(counts, columns=["different", "agree_disagree"])
        print("Claims", len(counts), "eligible", counts.gt(0).sum().to_dict(), "pairs", counts.sum().to_dict())
    return out


def run():
    for folder in (AUDIT, OUT, SPLITS):
        folder.mkdir(parents=True, exist_ok=True)
    repairs, sources = [], []
    for task, path in FILES.items():
        df, fixes = prepare(task)
        repairs.extend(fixes)
        sources.append((task, len(df), hashlib.sha256(path.read_bytes()).hexdigest()))
        if task == "fake_news_unlabeled":
            df.to_csv(OUT/f"{task}.csv", index=False)
            test = df
        else:
            clean = review(task, df)
            if task == "fake_news":
                train = clean
    pd.DataFrame(repairs, columns=["sample_id", "repair"]).to_csv(AUDIT/"repairs.csv", index=False)
    pd.DataFrame(sources, columns=["task", "rows", "sha256"]).to_csv(AUDIT/"sources.csv", index=False)
    repeated = test.text_b.map(key).isin(train.text_b.map(key))
    test.loc[repeated, ["sample_id"]].to_csv(AUDIT/"unlabeled_body_matches.csv", index=False)
    print("Prediction-only rows", len(test), "matching labeled bodies", repeated.sum())


if __name__ == "__main__":
    run()

