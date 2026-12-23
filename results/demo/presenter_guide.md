# Ten-minute demonstration

## Before the talk

From the assignment_paper folder in PowerShell, launch the local environment.

```powershell
..\.venv\Scripts\python.exe -m jupyterlab notebooks/09_prediction_demo.ipynb
```

Select the project Python kernel and run all cells once to load the models.
Return to the input panel and choose News label. Keep [the offline replay](replay.html)
open as a fallback. It contains recorded examples only. The [paper](../../paper/main.pdf)
and [comparison chart](../figures/ensemble_comparison.png) can be opened independently.
Keep the project directories together for live inference. The saved executed notebook
is a record of the run. Use the original notebook for live changes.

## 0–2 minutes · Why the split matters

“Suppose a fact-checker receives an article about a claim they have never
encountered. How well does an evaluation on familiar claims predict performance?”
Explain that 1,925 of 1,988 random stance test rows repeated a normalized claim
from training. Only 63 had unseen claims. Grouped folds had zero overlap for the recorded links. A group can
also reflect a shared article body. Near-duplicate review was partly automated.

## 2–4 minutes · News labels

Show the library opening. The weighted TF-IDF demo predicts True with a score
of about 64.4%. The story is fictional. Ask whether this output could prove
that the library opened. Explain that the model recognizes patterns associated
with dataset labels and cannot independently confirm an event.

## 4–6 minutes · Stance

Select Article stance and press Predict. Read the claim and article aloud.
The claim says the library will close tomorrow. The director denies it.
Ask the audience which label they would assign before discussing the output.
All five models returned Discuss. A human would expect Disagree. Switch
to Neural ensemble and press Predict again. Point out the class scores.
To try an alternative, replace the article with the sentence below and predict.
Let the live result speak for itself.

> مدیر کتابخانه اعلام کرد که کتابخانه مرکزی فردا تعطیل خواهد بود.

The director confirms closure in this version. Use Restore example to reset.
The comparison cell must be rerun after changing the fields.

## 6–8 minutes · What the full evaluation shows

Point to the five-fold chart. Weighted TF-IDF led on grouped news (83.92%
macro-F1). For stance, weighted TF-IDF fell from 57.97% to 47.71%, while
ParsBERT reached 52.97% on grouped folds. Equal averaging trailed the best
grouped models by 2.38 and 4.95 points. Live predictions use full-data
lexical fits and grouped fold 0 neural checkpoints. The published scores
come from separate held-out predictions across all five folds.

## 8–10 minutes · What aggregate scores miss

For each claim, consider two articles taking different positions. Count a
success only if both are classified correctly. Average over claims equally.
Across 436 claims, weighted TF-IDF scored 35.41% versus 33.46% for ParsBERT.
The 95% interval for ParsBERT minus weighted TF-IDF spans zero (−6.23 to
+2.33 points), so the comparison has no clear winner.

Hold the same 149 claims fixed. ParsBERT led by 7.64 points on 846 pairs.
On the 421 pairs where both articles were relevant, the lead reached 14.89
points. Both models scored lower. The lead grew by 7.24 points using unrounded
scores (95% interval +3.80 to +11.02). Only 17 claims
provided direct Agree–Disagree contrasts, so those results are exploratory.
Close by asking what evidence a reviewer would need before trusting a prediction.

## Questions

- **Did ParsBERT improve by 10.55 points?** Its own score rose by 0.28. Its margin over weighted TF-IDF moved from −5.28 to +5.27. The shift was +10.55 points (95% interval +6.41 to +14.52).
- **Where did the intervals come from?** We sampled whole groups with replacement 10,000 times. Each comparison used the same sampled groups for both models. We kept the middle 95% of the differences. This measures variation across groups with fixed predictions. It cannot show what retraining with other seeds would do.

- **Why macro-F1?** Each class contributes equally even though Discuss accounts for over half the stance data.
- **Did the ensemble help?** It improved on CNN–BiLSTM but fell behind the strongest individual model in every matched fold.
- **Can we generalize to new publishers?** These splits test unfamiliar groups inside the two corpora. A publisher or time split would require reliable metadata.
- **How fast is it?** The warm median for weighted news TF-IDF was 1.20 ms. The ParsBERT stance median was 266.05 ms. The benchmark used one short example per task and excluded model loading.
