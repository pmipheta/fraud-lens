# Model branch — RandomForest

- **Branch:** `model/random-forest`
- **Model key:** `random_forest_balanced`
- **Role:** champion (selected on validation)
## Validation metrics

| Metric | Value |
| --- | ---: |
| Validation PR-AUC | 0.8744 |
| Validation ROC-AUC | 0.9687 |
| Fit seconds | 18.04 |
| Test PR-AUC | 0.7794 |
| Test ROC-AUC | 0.9523 |
| Bootstrap 95% CI for test PR-AUC | [0.671, 0.885] |
| Rolling mean test PR-AUC | 0.7969 ± 0.0609 |

This branch isolates the RandomForest experiment. The shared pipeline and model code are intact; model-specific metadata lives in `model_configs/random-forest.json`.

~~~powershell
git switch model/random-forest
git pull --ff-only origin model/random-forest
~~~
