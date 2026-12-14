"""Resume five-fold training and export complete out-of-fold files only."""
import json
import sys
import numpy as np
import pandas as pd
import torch
from sklearn.metrics import f1_score

from pilot_models import ROOT, DEST, WEIGHTS, partition, run, bert_setup
from frozen_states import prepare

RESULTS = ROOT / "results/neural"
MODELS = ROOT / "models/neural"
METRICS = ROOT / "results/metrics"


def cached_setup(task):
    ids, states, masks = torch.load(prepare(task), map_location="cpu", weights_only=True)
    positions = {s:i for i,s in enumerate(ids)}
    assert len(positions) == len(ids) == len(states) == len(masks)
    def encode(rows):
        indices = [positions[s] for s in rows.sample_id]
        return states[indices], masks[indices]

    def setup(train, classes):
        # Reload the original last block and initialize a new head and optimizer per fold.
        model, _, optimizer, epochs, batch, config = bert_setup(train, classes)
        return model, encode, optimizer, epochs, batch, config
    return setup


def verify(task, protocol, fold, kind):
    pilot = (protocol == "grouped" and fold == 0 and
             (DEST/f"{task}_grouped_0_{kind}.json").exists())
    directory, weights = (DEST, WEIGHTS) if pilot else (RESULTS, MODELS)
    stem = f"{task}_{protocol}_{fold}_{kind}"
    train, valid, test = partition(task, protocol, fold, RESULTS)
    if pilot:
        name = f"{task}_{protocol}_{fold}_partitions.csv"
        pd.testing.assert_frame_equal(pd.read_csv(DEST/name), pd.read_csv(RESULTS/name))
    meta = json.loads((directory/f"{stem}.json").read_text())
    assert [meta[k] for k in ("task","model","protocol","fold")] == [task,kind,protocol,fold]
    assert [meta[k] for k in ("train","validation","test")] == list(map(len,[train,valid,test]))
    checkpoint = torch.load(weights/f"{stem}.pt", map_location="cpu", weights_only=True)
    assert meta["best_epoch"] == checkpoint["epoch"] == 1 + np.argmax(meta["val_macro_f1"])
    assert len(meta["val_macro_f1"]) == (3 if kind == "parsbert" else 4)
    labels = sorted(train.label.unique())
    assert labels == checkpoint["classes"]
    pred = pd.read_csv(directory/f"{stem}_predictions.csv", dtype={"label":str})
    keys = ["sample_id","fold","label"]
    pd.testing.assert_frame_equal(pred[keys], test[keys].reset_index(drop=True))
    scores = pred[["prob_"+s for s in labels]].to_numpy()
    assert np.isfinite(scores).all() and (scores>=0).all() and np.allclose(scores.sum(1),1)
    score = f1_score(test.label, np.array(labels)[scores.argmax(1)], average="macro")
    assert np.isclose(score, meta["macro_f1"])
    meta.pop("report")
    meta["source"] = str(directory.relative_to(ROOT))
    return pred, meta


def train_all(kind, tasks=("stance","fake_news"), threads=None):
    assert kind in ("parsbert","cnn_bilstm")
    threads = threads or (5 if kind == "parsbert" else 1)
    torch.set_num_threads(threads)
    RESULTS.mkdir(exist_ok=True)
    MODELS.mkdir(exist_ok=True)
    history = []
    for task in tasks:
        setup = None
        for protocol in ("grouped","random"):
            folds = []
            for fold in range(5):
                stem = f"{task}_{protocol}_{fold}_{kind}"
                pilot = protocol == "grouped" and fold == 0 and (DEST/f"{stem}.json").exists()
                if not pilot and not (RESULTS/f"{stem}.json").exists():
                    if kind == "parsbert" and setup is None:
                        setup = cached_setup(task)
                    run(kind, task, protocol, fold, RESULTS, MODELS, setup, threads)
                pred, meta = verify(task, protocol, fold, kind)
                print("Verified", stem, flush=True)
                folds.append(pred)
                history.append(meta)
            combined = pd.concat(folds, ignore_index=True)
            assert combined.sample_id.is_unique
            assert len(combined) == len(pd.read_csv(ROOT/f"data/processed/{task}.csv"))
            target = METRICS/f"{task}_{protocol}_{kind}_predictions.csv"
            temp = target.with_suffix(".partial")
            combined.to_csv(temp,index=False)
            temp.replace(target)
        del setup
    summary = pd.DataFrame(history)
    if set(tasks) == {"stance","fake_news"}:
        summary.to_csv(RESULTS/f"{kind}_training.csv", index=False)
    return summary


if __name__ == "__main__":
    train_all(sys.argv[1])
