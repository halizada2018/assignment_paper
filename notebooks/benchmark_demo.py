import json, platform
import torch
from demo_models import EXAMPLES, NAMES, predict, ROOT
import numpy as np
import pandas as pd

def benchmark():
    records, scores = [], []
    for task, fields in EXAMPLES.items():
        for name in NAMES:
            for _ in range(3):
                predict(task,name,*fields)
            for i in range(30):
                label, values, ms = predict(task,name,*fields)
                records.append(dict(task=task,model=name,iteration=i+1,ms=ms))
            print(task,name,label,flush=True)
            scores.append(dict(task=task,model=name,label=label,scores=values))
    frame = pd.DataFrame(records)
    summary = frame.groupby(["task","model"]).ms.agg(median_ms="median",p95_ms=lambda x:x.quantile(.95))
    return frame,summary,scores

def verify_predictions():
    for task in EXAMPLES:
        data = pd.read_csv(ROOT/f"data/processed/{task}.csv",dtype=str).set_index("sample_id")
        for name in ("cnn_bilstm","parsbert","ensemble"):
            saved = pd.read_csv(ROOT/f"results/metrics/{task}_grouped_{name}_predictions.csv")
            for row in saved.query("fold == 0").sort_values("sample_id").iloc[[0,-1]].to_dict("records"):
                x = data.loc[row["sample_id"]]
                _, scores, _ = predict(task,name,x.text_a,x.text_b)
                for label, val in scores.items():
                    np.testing.assert_allclose(val,row["prob_"+label],atol=1e-5)
    print("Verified 12 predictions against grouped fold 0.")

if __name__ == "__main__":
    torch.set_num_threads(4)
    verify_predictions()
    frame, summary, scores = benchmark()
    target = ROOT/"results/demo"
    target.mkdir(exist_ok=True)
    frame.to_csv(target/"timings.csv",index=False)
    summary.to_csv(target/"latency.csv")
    info = dict(examples=EXAMPLES, predictions=scores, python=platform.python_version(),
                torch=torch.__version__, threads=torch.get_num_threads(),processor=platform.processor())
    (target/"examples.json").write_text(json.dumps(info,indent=2,ensure_ascii=False),encoding="utf8")
    print(summary)
