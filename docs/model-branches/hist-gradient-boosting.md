# Model branch — HistGradientBoosting

- **Branch:** `model/hist-gradient-boosting`
- **Model key:** `hist_gradient_boosting`
- **Role:** candidate
## Validation metrics

| Metric | Value |
| --- | ---: |
| Validation PR-AUC | 0.8374 |
| Validation ROC-AUC | 0.9700 |
| Fit seconds | 14.40 |
| Test PR-AUC | 0.7180 |
| Test ROC-AUC | 0.9733 |
| Bootstrap 95% CI for test PR-AUC | [0.590, 0.833] |
| Rolling mean test PR-AUC | 0.7410 ± 0.0823 |

This branch isolates the HistGradientBoosting experiment. The shared pipeline and model code are intact; model-specific metadata lives in `model_configs/hist-gradient-boosting.json`.

~~~powershell
git switch model/hist-gradient-boosting
git pull --ff-only origin model/hist-gradient-boosting
~~~
