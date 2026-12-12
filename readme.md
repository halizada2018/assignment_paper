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
| 04 | Run TF-IDF logistic regression and save the baseline demo models |
| 05 | Set up the ParsBERT training experiment |
| 06 | Set up the CNN–BiLSTM training experiment |
| 07 | Combine the two neural models' held-out probabilities |
| 08 | Compute fold metrics and a comparison table for available predictions |
| 09 | Demonstrate both tasks and measure baseline latency |

Notebooks 05 and 06 are training templates. Complete their training and export steps before
using notebook 07. Notebook 08 can report the baseline as soon as notebook 04 has run.
Notebook 03 initially groups exact normalized bodies. Review near-duplicate candidates and
populate the optional reviewed-pairs file before describing the final evaluation as
controlling for near-duplicates.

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
