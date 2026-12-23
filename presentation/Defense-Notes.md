# Defense rehearsal notes

Use Presenter View during the talk. Read the short paragraphs aloud and keep the sources for questions.

## 1. Opening

Good morning, Dr. Mohammad and classmates.

I’m Husain Dad Alizada. Imagine a fact-checker reading a second article about a familiar claim.

Now imagine the claim itself is new. I wanted to know whether the same model works best in both situations.

I tested that question using two Persian datasets.

*Source — Alizada, The Effect of Train–Test Overlap on Persian Fake News and Stance Detection, title page. Logos from paper/aiiu.jpg and paper/mohe.jpg.*

## 2. When a new article repeats a familiar claim

Suppose a university announces a closure. One article confirms it and another denies it.

If we train on the first article and test on the second, the model has already seen the claim. The answer can still be different.

This is why I measured how much information crosses the split and tested what happens when we keep each claim together.

*Source — Alizada, The Effect of Train–Test Overlap on Persian Fake News and Stance Detection, §1. Fictional example.*

## 3. Literature review

Zarharan and colleagues gave us Persian articles labeled against claims. Samadi studied news classification, and Farahani developed the Persian language model we used.

Zhou showed why a familiar news source can influence scores. Lee studied repeated text.

Allaway and McKeown asked how well models handle new topics. Gardner tested linked examples, while Gururangan showed how one input can give away useful clues.

These studies shaped our tests.

*Source — Alizada, The Effect of Train–Test Overlap on Persian Fake News and Stance Detection, §2 and bibliography, including Samadi et al. (2021).*

## 4. Research gap and contribution

An overall score can hide two things. First, a model might recognize familiar wording.

Second, it might be good at rejecting irrelevant articles yet struggle with two relevant articles. We tested these possibilities separately.

Our contribution is a way to compare models on these Persian datasets using existing methods. We make no claim to have invented a new network.

*Source — Alizada, The Effect of Train–Test Overlap on Persian Fake News and Stance Detection, Research gap and matched-claim analysis, Table 9.*

## 5. Research questions

I asked three questions. First, does the best model change when the test claims are unfamiliar?

Second, do the two neural models correct each other’s errors when we combine them? Finally, if two articles take different positions on the same claim, can the model correctly label both?

I’ll return to each question at the end.

*Source — Alizada, The Effect of Train–Test Overlap on Persian Fake News and Stance Detection, §1.*

## 6. Two Persian datasets with different labels

In the news dataset, each example contains a headline and article. We predict its supplied true or false label.

In the stance dataset, we compare a claim with an article. The article might agree, disagree, discuss the issue or be unrelated.

An article can accurately report that someone denied a false claim. That is why stance and truth need separate labels.

*Source — Alizada, The Effect of Train–Test Overlap on Persian Fake News and Stance Detection, §3, references 7 and 24.*

## 7. Data cleaning and duplicate review

We standardized Persian characters and spacing so that spelling variations would not hide duplicates. We removed repeated copies and excluded two identical stance inputs with conflicting labels.

Two news rows had a shared body but different headlines and labels. We kept them together.

Our similarity rules identified candidate copies. We checked conflicts and borderline matches, but a complete manual review remains unfinished.

*Source — Alizada, The Effect of Train–Test Overlap on Persian Fake News and Stance Detection, §3 and Table 1.*

## 8. Train–test overlap under random splitting

Look at the gap between the bars. Of the stance examples, 1,925 had the exact same normalized claim in training.

Only 63 test rows had unseen claims. This includes different articles about a common claim.

It does not mean 97 percent were copies. For news, the count was only 241.

Grouping brought overlap under our rules to zero in both datasets. Similar topics or sources may still appear on both sides.

*Source — Alizada, The Effect of Train–Test Overlap on Persian Fake News and Stance Detection, Table 2 and results/tables/stance_claim_exposure.csv.*

## 9. Five-fold training and evaluation

We saved five test folds for each task and split rule. Each example served as a test case once per model and protocol.

We reserved the first of four inner folds for validation. The lexical classifiers learned their vocabulary from training rows.

Each neural fit used an inner validation fold to select its best epoch. The four pilot fits counted once in our total of 40.

The teal bar is higher in every grouped stance fold. The training sets overlap, so we cannot count these as five independent experiments.

*Source — Alizada, The Effect of Train–Test Overlap on Persian Fake News and Stance Detection, §4. Files in data/splits and results/metrics/held_out_decisions.csv.*

## 10. Models and hyperparameters

A hyperparameter is a setting we choose before training. Batch size tells us how many examples the model processes together.

An epoch is one pass through the fitting data. We chose configurations manually and ran pilots.

We compared ordinary and balanced logistic regression and selected neural checkpoints using validation scores. We did not run grid search or Bayesian optimization.

We used seed 42. Both networks used AdamW, weighted cross-entropy and gradient clipping at 1.0.

*Source — Alizada, The Effect of Train–Test Overlap on Persian Fake News and Stance Detection, Training settings and notebooks/pilot_models.py.*

## 11. The best stance model changed with the split

Always guessing Discuss gives 53.32% accuracy but misses all 342 agreements and disagreements. F1 balances how often predictions are right with how many true cases we find.

Macro-F1 gives each class equal weight. We then average five folds.

On news, its score barely changed and it led both comparisons. On stance, it fell by 10.27 points using the unrounded means.

ParsBERT stayed close to 53 and became the leader. The single-input models also declined.

Equal averaging never beat the best individual model. On grouped stance, it raised correct Discuss decisions from 641 to 726, but cut correct Agree decisions from 57 to 23.

*Source — Alizada, The Effect of Train–Test Overlap on Persian Fake News and Stance Detection, Table 3. results/tables/model_comparison.csv and confusion_matrices.csv.*

## 12. The stance lead shifted by 10.55 points

Start at the dashed line. Zero means a tie.

Each dot is ParsBERT’s score minus weighted TF-IDF’s. The line around it shows a 95% confidence interval.

Look at the top two rows. ParsBERT went from 5.28 points behind to 5.27 ahead.

The 10.55 points describe the change in the gap. ParsBERT itself gained only 0.28.

We sampled whole groups with replacement 10,000 times, using the same groups for each comparison. We kept the trained models fixed.

The ensemble also trailed ParsBERT by nearly five points on grouped stance. In the lower panel the first line crosses zero, so we cannot name a clear winner across all pairs.

The next slide explains the last two lines.

*Source — Alizada, The Effect of Train–Test Overlap on Persian Fake News and Stance Detection, Figure 2 and results/tables/stance_bootstrap.csv.*

## 13. Can the model label both articles correctly?

Take two articles with different labels about one claim. The model must get both right.

We average pairs within each claim, then give every claim equal weight. Across 436 claims, the result is inconclusive.

Now compare only the last two groups of bars. The same 149 claims appear in both.

We removed 425 pairs containing an unrelated article. Both scores fell, but weighted TF-IDF fell more.

ParsBERT already led by 7.64 points and its lead grew to 14.89. The increase is 7.24 points using unrounded scores.

On relevant pairs, ParsBERT did better on 43 claims, weighted TF-IDF on 8, and they tied on 98. A tie can mean both failed.

*Source — Alizada, The Effect of Train–Test Overlap on Persian Fake News and Stance Detection, Table 9 and results/tables/stance_matched_claims.csv, stance_bootstrap.csv.*

## 14. Live demonstration with a Persian denial

I’ll open notebook 09 and select stance detection. The claim says the central library will close tomorrow.

The director denies the report and says the library will open as usual. What label would you expect?

I expect Disagree. In the recorded run, all five systems returned Discuss.

This is a useful failure to examine. The demo uses full-data lexical models and fold 0 neural checkpoints.

It contributes no scores to our five-fold evaluation. If the notebook is unavailable, I can open results/demo/replay.html.

*Source — results/demo/examples.json and notebooks/09_prediction_demo.ipynb. Fictional input.*

## 15. Limitations and next experiments

The intervals tell us how the comparison varies when we resample these groups. They cannot tell us what would happen if we retrained with other seeds.

Grouping also changes which articles are available for training, so these results cannot tell us how much a model memorized. A short input can hide a denial at the end of a long report.

I would prioritize collecting more directly opposing articles with evidence spans, then repeat the experiment with longer inputs and independent sources.

*Source — Alizada, The Effect of Train–Test Overlap on Persian Fake News and Stance Detection, Limitations and future work.*

## 16. Conclusions for Persian news review

For news classification, weighted TF-IDF was a strong starting point. For unfamiliar claims, ParsBERT achieved the highest grouped macro-F1.

Combining the networks did not improve the best score. Even ParsBERT got both relevant articles right less than a quarter of the time on average.

My recommendation is to test the kind of articles reviewers actually receive and to keep people responsible for checking evidence. Thank you.

I welcome your questions.

*Source — Alizada, The Effect of Train–Test Overlap on Persian Fake News and Stance Detection, Conclusion.*
