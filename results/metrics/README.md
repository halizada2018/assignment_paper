# Metrics and predictions

Save one <task>_<protocol>_<model>_predictions.csv per model and protocol.
Each file contains sample_id, fold, label, and one prob_<label> column per class.
It contains one held-out prediction per labeled sample. Notebook 08 writes fold_metrics.csv.
