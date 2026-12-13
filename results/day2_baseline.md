# Day 2 · Persian text classification baseline

The grouped split had little effect on news macro-F1. Stance macro-F1 fell by
7.62 percentage points. The clearest limitation was failure to predict Agree
on any grouped test row.

| Task | Protocol | Accuracy | Macro-F1 | ROC-AUC |
|---|---|---:|---:|---:|
| News | Random | 0.8410 ± 0.0197 | 0.8364 ± 0.0205 | 0.8558 ± 0.0212 |
| News | Grouped | 0.8423 ± 0.0105 | 0.8379 ± 0.0112 | 0.8575 ± 0.0029 |
| Stance | Random | 0.6650 ± 0.0217 | 0.4776 ± 0.0217 | 0.8289 ± 0.0156 |
| Stance | Grouped | 0.6082 ± 0.0062 | 0.4014 ± 0.0156 | 0.7672 ± 0.0214 |

Values are five-fold means ± sample standard deviations. AUC uses true as
the positive news class and macro one-vs-rest for stance. Each of 2,999 news
and 1,988 stance rows received one held-out prediction per protocol.

## What changed

Random training partitions contained a member of the test row's group for
241 news rows and 1,925 stance rows. All grouped folds had zero such matches.
Among those 1,925 stance rows, the error rate rose from 33.19% to 39.06%.
The remaining 63 stance rows had 27 errors in each protocol. Training sets
also changed, so these results cannot isolate the causal effect of familiarity.
Day 1 used conservative shared-passage links with targeted inspection.
Exhaustive manual review of near duplicates remains incomplete.

Of 136 Agree examples, the random model identified five. The grouped model
classified 88 as Discuss and 48 as Unrelated. Grouped Disagree recall was
24.76% despite 92.73% precision. Report minority recall alongside accuracy.

## Reproduction

Run notebooks 03, 04 and 08 with the saved Day 1 data and groups. The fixed
logistic regression uses word unigrams and bigrams plus character 3–5 grams,
minimum document frequency two, default class weights and seed 42. All feature
fitting takes place inside each outer training partition. No tuning was performed.
The two full-data demo pipelines are used only by notebook 09. The 975 unlabeled
rows were excluded. See [fold scores](metrics/fold_metrics.csv),
[class metrics](tables/per_class.csv) and [confusion matrices](figures/baseline_confusion.png).
