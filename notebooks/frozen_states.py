"""Share only deterministic, label-free outputs of the pretrained frozen layers."""
import hashlib
import json
from pathlib import Path

import pandas as pd
import torch
from pilot_models import ROOT, BASE, SHA, SEED, bert_setup

CACHE = ROOT / "data/frozen_states"


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def cache_file(task):
    source = ROOT / f"data/processed/{task}.csv"
    hashes = json.loads((ROOT / "data/splits/outer_folds.json").read_text())["sha256_lf"]
    data_hash = hashlib.sha256(source.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    assert data_hash == hashes[f"data/processed/{task}.csv"]
    version = data_hash + SHA + digest(BASE/"vocab.txt") + digest(BASE/"config.json")
    return CACHE / f"{task}_{hashlib.sha256(version.encode()).hexdigest()[:16]}.pt"


def prepare(task):
    CACHE.mkdir(exist_ok=True)
    path = cache_file(task)
    if path.exists():
        return path
    torch.manual_seed(SEED)
    # The task head returned by bert_setup is discarded. encode uses only the frozen encoder.
    _, encode, _, _, _, _ = bert_setup(None, ["unused"])
    data = pd.read_csv(ROOT/f"data/processed/{task}.csv", usecols=["sample_id","text_a","text_b"], dtype=str)
    states, mask = encode(data)
    assert torch.isfinite(states).all() and not states.requires_grad
    temp = path.with_suffix(".partial")
    torch.save((data.sample_id.tolist(), states, mask), temp)
    temp.replace(path)
    print("Cached", task, states.shape, flush=True)
    return path


if __name__ == "__main__":
    torch.set_num_threads(5)
    for task in ("stance","fake_news"):
        prepare(task)
