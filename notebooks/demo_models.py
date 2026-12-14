"""Local inference for notebook 09. Demo fits never enter the evaluation tables."""
import time
from functools import lru_cache
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits
from prepare_data import normalize

ROOT = Path(__file__).resolve().parents[1]
MODELS = ROOT / "models"
EXAMPLES = {
    "fake_news": ("افتتاح کتابخانه جدید در مرکز شهر",
                  "شهرداری اعلام کرد که کتابخانه عمومی جدید روز شنبه با دو سالن مطالعه افتتاح شد."),
    "stance": ("کتابخانه مرکزی فردا تعطیل است.",
               "مدیر کتابخانه مرکزی خبر تعطیلی فردا را تکذیب کرد و گفت کتابخانه طبق روال عادی باز خواهد بود."),
}
NAMES = {"tfidf_logistic":"TF-IDF", "tfidf_balanced":"Weighted TF-IDF",
         "parsbert":"ParsBERT", "cnn_bilstm":"CNN–BiLSTM", "ensemble":"Neural ensemble"}


@threadpool_limits.wrap(limits=1, user_api="blas")
def fit_demo(task):
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import FeatureUnion, make_pipeline
    assert task in EXAMPLES
    features = FeatureUnion([
        ("word", TfidfVectorizer(ngram_range=(1, 2), min_df=2)),
        ("character", TfidfVectorizer(analyzer="char", ngram_range=(3, 5), min_df=2)),
    ])
    rows = pd.read_csv(ROOT / f"data/processed/{task}.csv", dtype=str)
    model = make_pipeline(features, LogisticRegression(class_weight="balanced", max_iter=1000, random_state=42))
    model.fit(rows.text_a + " " + rows.text_b, rows.label)
    joblib.dump(model, MODELS / f"{task}_tfidf_balanced_demo.joblib")


@lru_cache(None)
def classifier(task, name):
    if task not in EXAMPLES or name not in NAMES:
        raise ValueError("Select a listed task and model.")
    if name.startswith("tfidf"):
        model = joblib.load(MODELS / f"{task}_{name}_demo.joblib")
        return list(model.classes_), lambda a,b: model.predict_proba([a+" "+b])[0]
    if name == "ensemble":
        labels, first = classifier(task,"parsbert")
        other, second = classifier(task,"cnn_bilstm")
        assert labels == other
        return labels, lambda a,b: (first(a,b)+second(a,b))/2

    import torch
    from pilot_models import CNN, bert_setup, SHA
    torch.set_num_threads(4)
    ck = torch.load(MODELS / f"pilots/{task}_grouped_0_{name}.pt", weights_only=True, map_location="cpu")
    labels, config = ck["classes"], ck["config"]
    if name == "parsbert":
        from transformers.utils import logging
        logging.disable_progress_bar()
        logging.set_verbosity_error()
        assert config["sha256"] == SHA
        model, encode, _, _, _, _ = bert_setup(None, labels)
        def inputs(a,b):
            return encode(pd.DataFrame({"text_a":[a],"text_b":[b]}))
    else:
        vocab = config["vocab"]
        model = CNN(len(vocab)+3, len(labels))
        def inputs(a,b):
            x = [vocab.get(w,1) for w in a.split()[:32]] + [2]
            x.extend(vocab.get(w,1) for w in b.split()[:96-len(x)])
            ids = torch.tensor([x+[0]*(96-len(x))])
            return ids, ids.ne(0)
    model.load_state_dict(ck["state"])
    model.eval()

    @torch.inference_mode()
    def infer(a,b):
        return model(*inputs(a,b)).softmax(1)[0].numpy()
    return labels, infer


def predict(task, name, first, body):
    labels, infer = classifier(task,name)
    start = time.perf_counter()
    a, b = normalize(first), normalize(body)
    if not a or not b:
        raise ValueError("Enter both text fields.")
    values = infer(a,b)
    if not np.isfinite(values).all() or not np.isclose(values.sum(),1):
        raise ValueError("Invalid model scores.")
    result = dict(zip(labels, map(float,values)))
    return labels[values.argmax()], result, (time.perf_counter()-start)*1000


if __name__ == "__main__":
    for task in EXAMPLES:
        fit_demo(task)
        print("Saved", task, flush=True)
