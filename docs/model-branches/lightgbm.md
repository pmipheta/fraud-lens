# Model branch — LightGBM

- **Branch:** `model/lightgbm`
- **Model key:** `lightgbm_balanced`
- **Role:** candidate
## Validation metrics

| Metric | Value |
| --- | ---: |
| Validation PR-AUC | 0.8678 |
| Validation ROC-AUC | 0.9839 |
| Fit seconds | 2.68 |
| Test PR-AUC | 0.7614 |
| Test ROC-AUC | 0.9776 |
| Bootstrap 95% CI for test PR-AUC | [0.651, 0.870] |
| Rolling mean test PR-AUC | 0.7939 ± 0.0653 |

This branch isolates the LightGBM experiment. The shared pipeline and model code are intact; model-specific metadata lives in `model_configs/lightgbm.json`.

~~~powershell
git switch model/lightgbm
git pull --ff-only origin model/lightgbm
~~~
