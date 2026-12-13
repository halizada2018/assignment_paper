# Day 3 · Which inputs help Persian stance detection?

Class weighting improved grouped stance macro-F1 by 7.57 percentage points.
Removing the claim from the unweighted model also gave a small increase
(0.79 points). The latter result concerns a concatenated TF-IDF representation.
It cannot establish whether the claim is useful to a model that explicitly
represents relationships between texts.

## Five-fold experiments

Each cell gives mean macro-F1 ± sample standard deviation across the same five
saved folds for that task and protocol. Changes are grouped minus random means
in percentage points. There are 40 additional training runs beyond Day 2.

| Task and input | Random | Grouped | Change |
|---|---:|---:|---:|
| Stance, claim only | 0.3431 ± 0.0157 | 0.2473 ± 0.0092 | −9.58 |
| Stance, body only | 0.4876 ± 0.0187 | 0.4093 ± 0.0183 | −7.83 |
| Stance, both | 0.4776 ± 0.0217 | 0.4014 ± 0.0156 | −7.62 |
| Stance, both with class weighting | 0.5797 ± 0.0223 | 0.4771 ± 0.0278 | −10.27 |
| News, both | 0.8364 ± 0.0205 | 0.8379 ± 0.0112 | +0.15 |
| News, both with class weighting | 0.8387 ± 0.0159 | 0.8392 ± 0.0082 | +0.04 |

![Input comparisons and grouped recall](figures/stance_ablations.png)

All logistic models use word and character TF-IDF trained within each outer
training partition. Claim-only inputs use the normalized claim key. Balanced
weights use inverse label frequency in that partition. Class weighting was
added after observing Day 2 errors, making this an exploratory comparison
on the same folds. Neither thresholds nor hyperparameters were optimized on
held-out predictions. Grouping uses the Day 1 conservative shared-passage
review. Exhaustive semantic adjudication remains incomplete.

### Class-level trade-offs

Grouped stance accuracy changed from 60.82% to 60.77%. Weighting increased
Disagree recall from 24.76% to 51.94% and Unrelated recall from 49.32% to
75.94%, while Discuss recall fell from 81.98% to 61.60%. Only 3 of 136 Agree
instances were detected with weighting, compared with zero previously.
The weighted model made 17 Agree predictions, of which 14 were incorrect.

### Within-claim diagnostic

Across 436 claims contributing 1,697 different-label pairs, the mean
fraction of pairs with both labels correct was 35.41% with weighting,
26.92% for body only, 24.79% with both unweighted inputs and 0% for claim
only. Each claim counts once. The claim-only score is zero by construction
because the same claim always produces the same prediction within a fold.
No baseline correctly classified both articles in any of the 22 Agree versus
Disagree pairs. Those pairs come from only 17 claims and are dependent.

## CPU pilots on grouped fold 0

| Task | Model | Fit rows | Test rows | Accuracy | Macro-F1 | AUC |
|---|---|---:|---:|---:|---:|---:|
| fake news | tfidf balanced | 2398 | 601 | 0.8419 | 0.8380 | 0.8584 |
| fake news | tfidf logistic | 2398 | 601 | 0.8403 | 0.8354 | 0.8585 |
| fake news | parsbert | 1799 | 601 | 0.8153 | 0.8103 | 0.8546 |
| fake news | cnn bilstm | 1799 | 601 | 0.7354 | 0.7350 | 0.8118 |
| stance | body only | 1592 | 396 | 0.6237 | 0.4306 | 0.8009 |
| stance | claim only | 1592 | 396 | 0.5253 | 0.2570 | 0.6083 |
| stance | tfidf balanced | 1592 | 396 | 0.6263 | 0.5089 | 0.8015 |
| stance | tfidf logistic | 1592 | 396 | 0.6162 | 0.4180 | 0.7997 |
| stance | parsbert | 1191 | 396 | 0.6389 | 0.5735 | 0.8377 |
| stance | cnn bilstm | 1191 | 396 | 0.3788 | 0.2835 | 0.5532 |

All models within a task share test examples. Baselines used the full outer
training partition. Neural models reserved 401 stance or 599 news rows
for group-disjoint validation under seed 42. Both used inverse-frequency
cross-entropy from the inner training rows, with the earliest maximum
validation macro-F1 determining the checkpoint. Test rows were scored after
selection. AUC uses the true class for news and macro one-vs-rest for stance.

ParsBERT used 64 WordPiece tokens, cached frozen embeddings and 11 frozen
blocks, and three epochs of fine-tuning the last block and a masked mean
classification head. The CNN–BiLSTM used a training-only vocabulary, 96
whitespace tokens, packed sequences and four epochs. Short inputs can truncate
evidence. One fold gives no estimate of between-fold variation. These pilots
do not establish a ranking across the complete protocols. Keep settings
independent of pilot test scores when extending the study.

## Reproduction

Run the setup, definitions and Day 3 cells of notebook 04 after the Day 2
baseline. Run 05 and 06 for the two CPU pilots, then 08. The saved pilot JSON
files include validation histories and elapsed seconds. The timings include
data preparation and can reflect concurrent jobs.

[Five-fold summary](tables/model_comparison.csv) · [Per-class scores](tables/per_class.csv)
· [Pair scores](tables/stance_pair_scores.csv) · [Pilot comparison](pilots/grouped_fold0_comparison.csv)
· [Pilot class scores](pilots/grouped_fold0_per_class.csv)
