"""Shared fold-local training. Default entry point reproduces the Day 3 pilots."""
import copy
import hashlib
import json
import time
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from torch import nn
from sklearn.model_selection import StratifiedGroupKFold, StratifiedKFold
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score, classification_report

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "results/pilots"
WEIGHTS = ROOT / "models/pilots"
BASE = ROOT / "models/parsbert_base"
SHA = "4e0276452d76633de56e2eedc35d39f3dfe8d3038a2a192877787ae83105726e"
SEED = 42


def partition(task, protocol="grouped", fold=0, dest=DEST):
    assert task in ("fake_news", "stance")
    assert protocol in ("random", "grouped") and fold in range(5)
    manifest = json.loads((ROOT / "data/splits/outer_folds.json").read_text())
    for name, digest in manifest["sha256_lf"].items():
        if hashlib.sha256((ROOT/name).read_bytes().replace(b"\r\n", b"\n")).hexdigest() != digest:
            raise ValueError(f"Changed fold input: {name}")
    frame = pd.read_csv(ROOT / f"data/processed/{task}.csv", dtype=str)
    split = pd.read_csv(ROOT / f"data/splits/{task}_{protocol}.csv")
    rows = frame.merge(split, on="sample_id", validate="one_to_one")
    assert len(rows) == len(frame)
    pool = rows[rows.fold != fold]
    if protocol == "grouped":
        inner = StratifiedGroupKFold(n_splits=4, shuffle=True, random_state=SEED)
        train, valid = next(inner.split(pool, pool.label, pool.group_id))
    else:
        inner = StratifiedKFold(n_splits=4, shuffle=True, random_state=SEED)
        train, valid = next(inner.split(pool, pool.label))
    parts = [pool.iloc[train], pool.iloc[valid], rows[rows.fold == fold]]
    used = set()
    for part in parts:
        keys = part.group_id if protocol == "grouped" else part.sample_id
        assert not used.intersection(keys)
        assert set(part.label) == set(pool.label)
        used.update(keys)
    path = dest / f"{task}_{protocol}_{fold}_partitions.csv"
    ids = pd.concat([p[["sample_id","group_id","fold"]].assign(partition=s)
                     for p,s in zip(parts, ["train","validation","test"])], ignore_index=True)
    if path.exists():
        pd.testing.assert_frame_equal(ids, pd.read_csv(path))
    else:
        ids.to_csv(path, index=False)
    return parts


class CNN(nn.Module):
    def __init__(self, vocab, classes):
        super().__init__()
        self.emb = nn.Embedding(vocab, 64, padding_idx=0)
        self.conv = nn.Conv1d(64, 64, 3, padding=1)
        self.rnn = nn.LSTM(64, 48, batch_first=True, bidirectional=True)
        self.head = nn.Sequential(nn.Dropout(.2), nn.Linear(96, classes))

    def forward(self, ids, mask):
        x = self.conv(self.emb(ids).transpose(1,2)).relu().transpose(1,2)
        packed = nn.utils.rnn.pack_padded_sequence(x, mask.sum(1), batch_first=True, enforce_sorted=False)
        _, (h, _) = self.rnn(packed)
        return self.head(torch.cat((h[0], h[1]), dim=1))


def cnn_setup(train, classes):
    freq = Counter(w for s in [*train.text_a, *train.text_b] for w in s.split())
    vocab = {w:i for i,(w,_) in enumerate(freq.most_common(19997), 3)}
    def encode(rows):
        ids = torch.zeros((len(rows),96), dtype=torch.long)
        for i,(a,b) in enumerate(zip(rows.text_a, rows.text_b)):
            first = [vocab.get(w,1) for w in a.split()[:32]]
            second = [vocab.get(w,1) for w in b.split()[:95-len(first)]]
            values = first + [2] + second
            ids[i,:len(values)] = torch.tensor(values)
        return ids, ids.ne(0)
    model = CNN(len(vocab)+3, len(classes))
    return model, encode, torch.optim.AdamW(model.parameters(), lr=.002), 4, 32, {"vocab":vocab,"length":96}


def run(kind, task, protocol="grouped", fold=0, dest=DEST, weights=WEIGHTS,
        setup_fn=None, threads=4):
    torch.set_num_threads(threads)
    torch.manual_seed(SEED)
    dest.mkdir(parents=True, exist_ok=True)
    weights.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter()
    train, valid, test = partition(task, protocol, fold, dest)
    classes = sorted(train.label.unique())
    stem = f"{task}_{protocol}_{fold}_{kind}"
    print(stem, len(train), len(valid), len(test), flush=True)
    setup = setup_fn or {"cnn_bilstm":cnn_setup, "parsbert":bert_setup}[kind]
    model, encode, optimizer, epochs, batch, config = setup(train, classes)
    inputs, validation = encode(train), encode(valid)
    y = torch.tensor([classes.index(s) for s in train.label])
    loss_fn = nn.CrossEntropyLoss(weight=len(train)/(len(classes)*torch.bincount(y).float()))

    @torch.no_grad()
    def predict(data):
        model.eval()
        return torch.cat([model(x,m).softmax(1) for x,m in zip(*(t.split(batch) for t in data))]).numpy()

    history = []
    best_score = -1
    for epoch in range(1, epochs+1):
        model.train()
        for idx in torch.randperm(len(train)).split(batch):
            optimizer.zero_grad(set_to_none=True)
            loss = loss_fn(model(*(t[idx] for t in inputs)), y[idx])
            if not torch.isfinite(loss):
                raise ValueError("Non-finite loss")
            loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), 1.)
            optimizer.step()
        val_pred = np.array(classes)[predict(validation).argmax(1)]
        score = f1_score(valid.label, val_pred, average="macro")
        print(stem, epoch, "validation macro-F1", round(score,4), flush=True)
        history.append(float(score))
        if score > best_score:
            best_score, best_epoch, state = score, epoch, copy.deepcopy(model.state_dict())
    model.load_state_dict(state)
    torch.save(dict(state=state, classes=classes, config=config, epoch=best_epoch), weights/f"{stem}.pt")
    scores = predict(encode(test))
    assert np.isfinite(scores).all() and np.allclose(scores.sum(axis=1), 1)
    pred = np.array(classes)[scores.argmax(1)]
    output = test[["sample_id","fold","label"]].copy()
    output[["prob_"+c for c in classes]] = scores
    output.to_csv(dest/f"{stem}_predictions.csv", index=False)
    auc = (roc_auc_score(test.label.eq("true"), scores[:,1]) if len(classes)==2
           else roc_auc_score(test.label, scores, labels=classes, multi_class="ovr", average="macro"))
    result = dict(task=task, model=kind, protocol=protocol, fold=fold, train=len(train),
                  validation=len(valid), test=len(test), best_epoch=best_epoch, val_macro_f1=history,
                  macro_f1=f1_score(test.label,pred,average="macro"), accuracy=accuracy_score(test.label,pred),
                  roc_auc=auc, seconds=round(time.perf_counter()-start,1),
                  report=classification_report(test.label,pred,output_dict=True,zero_division=0))
    (dest/f"{stem}.json").write_text(json.dumps(result,indent=2))
    print(stem, "test macro-F1", result["macro_f1"], "seconds", result["seconds"], flush=True)
    return result


class LastBlock(nn.Module):
    def __init__(self, block, count):
        super().__init__()
        self.block = block
        self.head = nn.Sequential(nn.Dropout(.1), nn.Linear(768, count))

    def forward(self, hidden, mask):
        bias = (1-mask[:,None,None,:].float()) * -10000.
        x = self.block(hidden, attention_mask=bias)
        if isinstance(x, tuple):
            x = x[0]
        return self.head((x * mask.unsqueeze(-1)).sum(1) / mask.sum(1, keepdim=True))


def bert_setup(train, classes):
    from transformers import BertModel, BertTokenizer
    with (BASE/"pytorch_model.bin").open("rb") as src:
        assert hashlib.file_digest(src, "sha256").hexdigest() == SHA
    tok = BertTokenizer.from_pretrained(str(BASE), local_files_only=True, do_lower_case=True)
    encoder, info = BertModel.from_pretrained(str(BASE), local_files_only=True, add_pooling_layer=False,
                                             weights_only=True, output_loading_info=True, attn_implementation="eager")
    assert not info["missing_keys"] and not info["mismatched_keys"], info
    assert tok.vocab_size == encoder.config.vocab_size
    block = encoder.encoder.layer[-1]
    encoder.encoder.layer = encoder.encoder.layer[:-1]
    encoder.config.num_hidden_layers = 11
    encoder.requires_grad_(False).eval()
    model = LastBlock(block, len(classes))

    @torch.no_grad()
    def encode(rows):
        # Only frozen blocks are cached. No statistics are fitted on validation or test.
        tokens = tok(rows.text_a.tolist(), rows.text_b.tolist(), padding="max_length",
                     truncation="longest_first", max_length=64, return_tensors="pt")
        assert tokens.input_ids.eq(tok.unk_token_id).sum() < tokens.attention_mask.sum() * .5
        states = torch.empty((len(rows),64,768))
        for i in range(0, len(rows), 16):
            states[i:i+16] = encoder(**{k:v[i:i+16] for k,v in tokens.items()}).last_hidden_state
            if len(rows) > 1 and i % 320 == 0:
                print("Frozen encoder", i, "/", len(rows), flush=True)
        return states, tokens.attention_mask
    opt = torch.optim.AdamW([{"params":block.parameters(),"lr":2e-5},
                             {"params":model.head.parameters(),"lr":.001}])
    return model, encode, opt, 3, 16, {"sha256":SHA,"length":64,"frozen_blocks":11}


if __name__ == "__main__":
    import sys
    for task_name in ("stance", "fake_news"):
        run(sys.argv[1], task_name)
