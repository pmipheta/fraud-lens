# Model branch — XGBoost

- **Branch:** `model/xgboost`
- **Model key:** `xgboost_weighted`
- **Role:** candidate
## Validation metrics

| Metric | Value |
| --- | ---: |
| Validation PR-AUC | 0.8460 |
| Validation ROC-AUC | 0.9931 |
| Fit seconds | 2.91 |
| Test PR-AUC | 0.7627 |
| Test ROC-AUC | 0.9773 |
| Bootstrap 95% CI for test PR-AUC | [0.652, 0.871] |
| Rolling mean test PR-AUC | 0.7799 ± 0.0619 |

This branch isolates the XGBoost experiment. The shared pipeline and model code are intact; model-specific metadata lives in `model_configs/xgboost.json`.

~~~powershell
git switch model/xgboost
git pull --ff-only origin model/xgboost
~~~
