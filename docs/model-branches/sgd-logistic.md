# Model branch — SGD Logistic

- **Branch:** `model/sgd-logistic`
- **Model key:** `sgd_logistic_balanced`
- **Role:** candidate
## Validation metrics

| Metric | Value |
| --- | ---: |
| Validation PR-AUC | 0.6340 |
| Validation ROC-AUC | 0.9832 |
| Fit seconds | 1.90 |
| Test PR-AUC | 0.6461 |
| Test ROC-AUC | 0.9747 |
| Bootstrap 95% CI for test PR-AUC | [0.517, 0.780] |
| Rolling mean test PR-AUC | 0.4273 ± 0.1767 |

This branch isolates the SGD Logistic experiment. The shared pipeline and model code are intact; model-specific metadata lives in `model_configs/sgd-logistic.json`.

~~~powershell
git switch model/sgd-logistic
git pull --ff-only origin model/sgd-logistic
~~~
