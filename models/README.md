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

Day 4 uses the same configurations for the remaining folds. Each task and
model has its original grouped fold 0 checkpoint in pilots/ and nine more in
neural/. See results/neural/*_training.csv for selected epochs. ParsBERT uses
the unmodified base checkpoint for each fold. Cached features under
data/frozen_states/ contain only outputs of the frozen layers in evaluation
mode and can be regenerated locally. Treat these features as derived data.
