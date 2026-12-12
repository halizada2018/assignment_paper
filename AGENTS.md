# Project guidance

- Preserve the source datasets and reference PDFs. Write derived data under data/ and evaluation outputs under results/.
- Keep article-level true/false labels and claim-relative stance labels in separate tasks.
- Use the saved outer splits for all model comparisons. Fit preprocessing, tune hyperparameters, and select checkpoints from training or validation rows within the relevant fold.
- For the grouped protocol, keep repeated claims and confirmed duplicates within one fold. Describe whether near-duplicate review has been completed.
- Report only measured results. Keep exploratory audits, held-out evaluation, and full-data demo fits clearly identified.
- Use paper/main.tex and paper/references.bib for manuscript updates. Keep notebook outputs clear when changing templates.
