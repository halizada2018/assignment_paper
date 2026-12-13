# Models

Notebook 04 writes <task>_tfidf_logistic_demo.joblib for the local demo.
Keep neural checkpoints in model- and task-specific subfolders. Identify the protocol and fold
in checkpoint names or run metadata. Load serialized models only from sources you trust.

Notebook 05 downloads HooshvareLab/bert-fa-base-uncased at revision
a04aa40c97bcdde570ae11986a534542c2995a62 into parsbert_base/. The pilot checks
the SHA-256 digest of the PyTorch weights before loading. The frozen base is
excluded from version control. ParsBERT pilot checkpoints under pilots/ contain
the last transformer block and task head only. CNN checkpoints include their
training vocabulary. Both store class order and selected epoch.
The CPU pilots used PyTorch 2.15.0+cpu and Transformers 5.14.1.
