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
| 05 | Fine-tune the final ParsBERT block and task head across both five-fold protocols |
| 06 | Train CNN–BiLSTM from scratch on the same partitions |
| 07 | Combine the two neural models' held-out probabilities |
| 08 | Compute fold metrics and a comparison table for available predictions |
| 09 | Try both Persian tasks, compare five models and inspect measured latency |

## Live demonstration

Open [notebook 09](notebooks/09_prediction_demo.ipynb) in the project kernel and
run all cells. See the [presenter guide](results/demo/presenter_guide.md) or
open the [offline replay](results/demo/replay.html) for recorded examples.
The two lexical variants use full-data demo fits. The neural options use
grouped fold 0. Keep the local ParsBERT base files from notebook 05.
To recreate the weighted fits run `python notebooks/demo_models.py`.
To repeat the checks and replace the local benchmark outputs run
`python notebooks/benchmark_demo.py`. Published timings describe the original run.

Notebooks 05 and 06 call [the fold runner](notebooks/train_folds.py) with the
[Day 3 model definitions](notebooks/pilot_models.py). Run the notebooks in
separate kernels after 03, or use the following commands after downloading
the pinned base checkpoint in notebook 05.

```powershell
python notebooks/train_folds.py parsbert
python notebooks/train_folds.py cnn_bilstm
```

The runner verifies completed runs and resumes missing folds. It counts each
verified grouped fold 0 pilot once, using the saved validation partition and
checkpoint. It trains that fold if the pilot is absent. New partitions and
per-fold logs are under results/neural/ and new checkpoints under models/neural/.
The runner writes combined probability files under results/metrics/ only after
verifying all five folds for a task and protocol. Run 08 for individual results.
Use 07 only for the separate ensemble experiment, then rerun 08.
Keep outputs from changed training recipes in separate directories.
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

## Research defense

Open the [16-slide PowerPoint](presentation/Research-Defense.pptx) in Presenter View or use the [rehearsal notes](presentation/Defense-Notes.md). The [demonstration guide](results/demo/presenter_guide.md) covers the live example and common questions.

Slides 11–13 explain the model rankings, [confidence intervals](results/figures/stance_uncertainty.png) and [matched claims](results/tables/stance_matched_claims.csv). Run `python notebooks/stance_uncertainty.py` from the project root to recompute the statistics from saved predictions without retraining.
