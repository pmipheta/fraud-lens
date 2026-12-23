# Model branch — Logistic Regression

- **Branch:** `model/logistic`
- **Model key:** `logistic_balanced`
- **Role:** candidate
## Validation metrics

| Metric | Value |
| --- | ---: |
| Validation PR-AUC | 0.8431 |
| Validation ROC-AUC | 0.9820 |
| Fit seconds | 0.66 |
| Test PR-AUC | 0.7150 |
| Test ROC-AUC | 0.9768 |
| Bootstrap 95% CI for test PR-AUC | [0.582, 0.848] |
| Rolling mean test PR-AUC | 0.7064 ± 0.0862 |

This branch isolates the Logistic Regression experiment. The shared pipeline and model code are intact; model-specific metadata lives in `model_configs/logistic.json`.

~~~powershell
git switch model/logistic
git pull --ff-only origin model/logistic
~~~
