# Tables

Notebook 08 writes model_comparison.csv. Use it to populate the manuscript's results table
once the protocols and models are finalized.

Means and sample standard deviations are across five outer folds. Macro-F1
weights all classes equally. Binary ROC-AUC uses prob_true. Stance ROC-AUC
is macro one-vs-rest. protocol_difference.csv reports grouped minus random.
per_class.csv and confusion_matrices.csv pool out-of-fold counts for each task,
protocol and model. Zero predicted instances yield zero precision by convention.
The figures directory contains the corresponding baseline confusion plot.
