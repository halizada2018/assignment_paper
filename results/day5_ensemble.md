# Day 5 · Does the neural ensemble improve macro-F1?

**No.** On grouped folds, equal-weight averaging trailed weighted TF-IDF by
2.38 percentage points for news and ParsBERT by 4.95 points for stance.
For each task and split protocol, the single model with the highest mean
macro-F1 also beat the ensemble on all five matched folds.

## Five-fold estimates

| Task | Protocol | Ensemble macro-F1 ± SD | Best individual | Its macro-F1 | Difference (points) |
|---|---|---:|---|---:|---:|
| News | Random | 82.10 ± 1.33% | Weighted TF-IDF | 83.87% | −1.78 |
| News | Grouped | 81.54 ± 0.48% | Weighted TF-IDF | 83.92% | −2.38 |
| Stance | Random | 49.99 ± 3.68% | Weighted TF-IDF | 57.97% | −7.98 |
| Stance | Grouped | 48.03 ± 3.05% | ParsBERT | 52.97% | −4.95 |

Differences use unrounded fold means. SD is the sample standard deviation
across folds. The best individual is identified once per task and protocol,
using the highest five-fold mean for descriptive comparison. No held-out
scores were used to change ensemble weights.

| Task | Protocol | Ensemble accuracy | Ensemble ROC-AUC |
|---|---|---:|---:|
| News | Random | 82.49% | 0.8507 |
| News | Grouped | 82.03% | 0.8460 |
| Stance | Random | 58.50% | 0.7868 |
| Stance | Grouped | 59.67% | 0.7684 |

![Individual and ensemble fold scores](figures/ensemble_comparison.png)

## Which predictions changed?

**News.** Relative to weighted TF-IDF on grouped rows, the ensemble corrected
62 errors but introduced 129. Relative to ParsBERT alone, it corrected 78
and introduced 87. It beat CNN–BiLSTM on all five folds.

**Stance.** On grouped rows the ensemble corrected 180 ParsBERT errors
and introduced 186. The small net difference in correct predictions hides
a change in class performance. ParsBERT correctly identified 57 of 136
Agree examples, while the ensemble identified 23. Agree recall fell from
41.91% to 16.91%. For Discuss, correct predictions rose from 641 to 726
out of 1,060. Macro-F1 gives each class equal weight, so improved performance
on the most frequent class can coexist with a lower macro-F1.

**Within-claim discrimination.** Across 436 claims contributing 1,697
different-label pairs, the ensemble classified both articles correctly
26.52% of the time when each claim received equal weight. ParsBERT reached
33.46% and weighted TF-IDF reached 35.41%. For the exploratory subset of
22 Agree–Disagree pairs from 17 claims the corresponding scores were 17.65%,
26.47% and zero. Pairs can share articles.

## Verification and scope

Notebook 07 validates all eight neural input files against the saved fold
assignments, labels, class columns and input hashes. It takes the arithmetic
mean of the two class probability vectors and uses no learned combiner.
Notebook 08 evaluates the highest-probability class and computes binary
ROC-AUC for the true news label and macro one-vs-rest AUC for stance.
The 2,999 news and 1,988 stance examples occur once per protocol, for
9,974 verified ensemble predictions. No unlabeled examples or demo fits enter
the comparison. The four earlier pilot fits count once in their outer folds.

These findings apply to this fixed ensemble, seed, grouping procedure and
training budget. The grouped protocol controls recorded components. Day 1
used targeted inspection and automated passage checks, with exhaustive manual
near-duplicate review still incomplete. These are descriptive results.

[All estimates](tables/model_comparison.csv) · [Matched comparisons](tables/ensemble_comparison.csv)
· [Fold differences](tables/ensemble_fold_differences.csv) · [Coverage](metrics/ensemble_coverage.csv)
· [Per-class scores](tables/per_class.csv) · [Within-claim scores](tables/stance_pair_scores.csv)
