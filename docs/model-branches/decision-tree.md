# Model branch — DecisionTree

- **Branch:** `model/decision-tree`
- **Model key:** `decision_tree_balanced`
- **Role:** candidate
## Validation metrics

| Metric | Value |
| --- | ---: |
| Validation PR-AUC | 0.5068 |
| Validation ROC-AUC | 0.8653 |
| Fit seconds | 7.29 |
| Test PR-AUC | 0.4308 |
| Test ROC-AUC | 0.8550 |
| Bootstrap 95% CI for test PR-AUC | [0.311, 0.572] |
| Rolling mean test PR-AUC | 0.5458 ± 0.0703 |

This branch isolates the DecisionTree experiment. The shared pipeline and model code are intact; model-specific metadata lives in `model_configs/decision-tree.json`.

~~~powershell
git switch model/decision-tree
git pull --ff-only origin model/decision-tree
~~~
