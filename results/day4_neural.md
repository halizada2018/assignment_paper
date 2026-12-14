# Day 4 · Five-fold neural evaluation

**The model with the highest grouped macro-F1 depends on the task.**
Weighted TF-IDF led news classification (0.8392). ParsBERT led stance detection
(0.5297). The change between split protocols was small for ParsBERT in both tasks.
CNN–BiLSTM lost 7.71 percentage points of macro-F1 on grouped stance.

## Held-out results

The table gives unweighted five-fold means and sample standard deviations.
AUC uses the true news label or macro one-vs-rest stance scores.

| Task | Model | Split | Macro-F1 | Accuracy | ROC-AUC |
|---|---|---|---:|---:|---:|
| News | ParsBERT | Random | 0.8219 ± 0.0128 | 0.8253 ± 0.0139 | 0.8543 ± 0.0197 |
| News | ParsBERT | Grouped | 0.8182 ± 0.0128 | 0.8233 ± 0.0116 | 0.8513 ± 0.0026 |
| News | CNN–BiLSTM | Random | 0.7326 ± 0.0307 | 0.7392 ± 0.0284 | 0.7996 ± 0.0288 |
| News | CNN–BiLSTM | Grouped | 0.7399 ± 0.0128 | 0.7459 ± 0.0124 | 0.7986 ± 0.0113 |
| Stance | ParsBERT | Random | 0.5269 ± 0.0431 | 0.6066 ± 0.0536 | 0.8133 ± 0.0283 |
| Stance | ParsBERT | Grouped | 0.5297 ± 0.0435 | 0.5998 ± 0.0464 | 0.8046 ± 0.0337 |
| Stance | CNN–BiLSTM | Random | 0.3382 ± 0.0162 | 0.4341 ± 0.0459 | 0.6044 ± 0.0103 |
| Stance | CNN–BiLSTM | Grouped | 0.2611 ± 0.0165 | 0.4134 ± 0.0286 | 0.5275 ± 0.0223 |

![Fold scores and means](figures/neural_comparison.png)

## Does the model distinguish positions on the same claim?

For each of 436 eligible claims, compute the proportion of different-label
article pairs classified correctly on both sides, then give each claim equal
weight. Across 1,697 pairs, weighted TF-IDF scored 35.41%, ParsBERT 33.46%
and CNN–BiLSTM 5.56%. The highest overall stance macro-F1 therefore did not
translate to the highest score on this diagnostic. On the exploratory
Agree–Disagree subset, ParsBERT scored 26.47% and the other two models
scored zero. The subset contains only 22 pairs from 17 claims.

ParsBERT correctly identified 57 of 136 Agree examples under grouping. Its
245 Agree predictions included 188 false positives, giving 23.27% precision
and 41.91% recall. Weighted TF-IDF identified only 3 of 136.

## Protocol and limitations

The four verified Day 3 grouped fold 0 runs count once alongside 36 new fits.
All 19,948 neural predictions were checked against saved labels and folds.
The 975 unlabeled news records were excluded. Random validation used a stratified
row split. Grouped train, validation and test partitions shared no saved component.
The Day 1 near-duplicate review used automated rules and targeted inspection.
Exhaustive manual adjudication remains incomplete.

The first of four inner splits supplied validation rows. Both networks used
training-only inverse class frequencies and the earliest maximum validation
macro-F1. ParsBERT fine-tuned the last block and classifier for three epochs
with 64 WordPiece tokens. Only the fixed pretrained encoder outputs were reused.
CNN–BiLSTM trained for four epochs with a fresh vocabulary and a 96-token limit.
Both limits can truncate evidence. The fixed classical models used the entire
outer training partition. Class weighting followed exploratory Day 2 analysis.
The results describe this seed and these corpora. Fold differences do not
establish a causal effect of overlap or statistical equivalence. Run durations
include concurrent activity and an unusually long interruption, and exclude
shared cache creation for new fits. They are unsuitable as speed benchmarks.

## Reproduction

Use notebooks 05, 06 and 08 with the saved Day 1 data and Day 2 folds.
See [ParsBERT histories](neural/parsbert_training.csv),
[CNN–BiLSTM histories](neural/cnn_bilstm_training.csv),
[fold metrics](metrics/fold_metrics.csv), [class scores](tables/per_class.csv)
and [pair diagnostics](tables/stance_pair_scores.csv). Ensemble evaluation
is a separate experiment.
