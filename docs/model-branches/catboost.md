# Model branch — CatBoost

- **Branch:** `model/catboost`
- **Model key:** `catboost_balanced`
- **Role:** candidate
## Validation metrics

| Metric | Value |
| --- | ---: |
| Validation PR-AUC | 0.8679 |
| Validation ROC-AUC | 0.9803 |
| Fit seconds | 8.48 |
| Test PR-AUC | 0.7573 |
| Test ROC-AUC | 0.9745 |
| Bootstrap 95% CI for test PR-AUC | [0.644, 0.868] |
| Rolling mean test PR-AUC | 0.7766 ± 0.0701 |

This branch isolates the CatBoost experiment. The shared pipeline and model code are intact; model-specific metadata lives in `model_configs/catboost.json`.

~~~powershell
git switch model/catboost
git pull --ff-only origin model/catboost
~~~
