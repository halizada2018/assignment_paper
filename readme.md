# Persian Fake News and Stance Detection

This project measures how train–test overlap affects two Persian text classification tasks.
The datasets and experiment are described in [the LaTeX manuscript](paper/main.tex).

## Setup

From the project root, create or activate a Python environment, then run:

```powershell
python -m pip install -r requirements.txt
python -m jupyterlab
```

## Notebook order

| Notebook | Purpose |
| --- | --- |
| 01 | Inspect the local Kaggle archive and article-to-claim stance dataset |
| 02 | Normalize Persian inputs and write processed CSVs |
| 03 | Create random and grouped fold assignments |
| 04 | Run TF-IDF baselines, stance ablations and balanced logistic regression |
| 05 | Pilot partial ParsBERT fine-tuning on grouped fold 0 for both tasks |
| 06 | Pilot CNN–BiLSTM training on the same partitions |
| 07 | Combine the two neural models' held-out probabilities |
| 08 | Compute fold metrics and a comparison table for available predictions |
| 09 | Demonstrate both tasks and measure baseline latency |

Notebooks 05 and 06 use [the shared pilot code](notebooks/pilot_models.py). They save
grouped fold 0 outputs in results/pilots/. Notebook 08 compares pilots with baselines
on those same test rows in a separate table. Notebook 07 requires full out-of-fold
neural probabilities for all five folds and cannot use pilot files.
Notebook 08 can report the original baseline as soon as notebook 04 has run.
Notebook 02 runs the [Day 1 audit](data/audit/README.md). Notebook 03 uses the resulting
components, including conservative shared-passage links. The review combines automated
checks with targeted inspection. Exhaustive manual adjudication remains incomplete.

Raw inputs are under Dataset/. The 975-row Kaggle test file is unlabeled and can be used
to generate predictions. Performance metrics come from held-out folds of labeled data.
Review the [split template](data/splits/README.md) and [prediction format](results/metrics/README.md)
before adding models.

## Manuscript

Compile from the paper directory with pdfLaTeX and BibTeX.

```powershell
cd paper
pdflatex main
bibtex main
pdflatex main
pdflatex main
```
