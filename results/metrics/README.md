# Metrics and predictions

Save one <task>_<protocol>_<model>_predictions.csv per model and protocol.
Each file contains sample_id, fold, label, and one prob_<label> column per class.
It contains one held-out prediction per labeled sample. Notebook 08 writes fold_metrics.csv.

Notebook 03 records test exposure to training groups in split_audit.csv.
Notebook 04 fits a fresh pipeline on each outer training partition. Full-data
demo fits under models/ are excluded from evaluation. Notebook 08 validates
predictions and exports held_out_decisions.csv with class and error flags.
The exposed column denotes a group present in the corresponding training set.
For subset comparisons, overlap_errors.csv uses the random exposure flag for
both predictions of the same sample. Fold numbers cannot be paired across protocols.
