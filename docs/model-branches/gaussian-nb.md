# Model branch — GaussianNB

- **Branch:** `model/gaussian-nb`
- **Model key:** `gaussian_nb`
- **Role:** candidate
## Validation metrics

| Metric | Value |
| --- | ---: |
| Validation PR-AUC | 0.0500 |
| Validation ROC-AUC | 0.9624 |
| Fit seconds | 0.12 |
| Test PR-AUC | 0.0558 |
| Test ROC-AUC | 0.9576 |
| Bootstrap 95% CI for test PR-AUC | [0.040, 0.075] |
| Rolling mean test PR-AUC | 0.0726 ± 0.0518 |

This branch isolates the GaussianNB experiment. The shared pipeline and model code are intact; model-specific metadata lives in `model_configs/gaussian-nb.json`.

~~~powershell
git switch model/gaussian-nb
git pull --ff-only origin model/gaussian-nb
~~~
