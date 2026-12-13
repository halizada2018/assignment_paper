# Split assignments

Notebook 03 writes <task>_<protocol>.csv with sample_id, fold, and group_id.
The corresponding outer training set contains every row assigned to a different fold.

Day 2 uses five folds with shuffle and seed 42, StratifiedKFold by row and
StratifiedGroupKFold by component. Fold IDs are zero-based. Notebook 03 verifies
existing assignments on rerun. outer_folds.json pins the processed datasets,
component maps and all four split files by SHA-256 after CRLF to LF conversion.
Version all eight files and their manifest together if changing the protocol.
Use a fresh results directory for a new data revision.

Notebook 02 writes the two reviewed pair lists and <task>_groups.csv. Links describe
shared passages for conservative grouping. They do not certify identical facts or labels.
Group IDs are opaque component names based on original sample IDs. A removed row can
still name a component. See ../audit/README.md. Make policy changes in prepare_data.py
before rerunning notebooks 02 and 03. Regenerate affected predictions after any change.
