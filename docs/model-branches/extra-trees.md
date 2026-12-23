# Model branch — ExtraTrees

- **Branch:** `model/extra-trees`
- **Model key:** `extra_trees_balanced`
- **Role:** candidate
## Validation metrics

| Metric | Value |
| --- | ---: |
| Validation PR-AUC | 0.8582 |
| Validation ROC-AUC | 0.9823 |
| Fit seconds | 4.18 |
| Test PR-AUC | 0.7695 |
| Test ROC-AUC | 0.9679 |
| Bootstrap 95% CI for test PR-AUC | [0.658, 0.878] |
| Rolling mean test PR-AUC | 0.7778 ± 0.0817 |

This branch isolates the ExtraTrees experiment. The shared pipeline and model code are intact; model-specific metadata lives in `model_configs/extra-trees.json`.

~~~powershell
git switch model/extra-trees
git pull --ff-only origin model/extra-trees
~~~
