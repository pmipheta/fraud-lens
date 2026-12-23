# Model branch — LDA

- **Branch:** `model/lda`
- **Model key:** `lda`
- **Role:** candidate
## Validation metrics

| Metric | Value |
| --- | ---: |
| Validation PR-AUC | 0.8561 |
| Validation ROC-AUC | 0.9864 |
| Fit seconds | 0.27 |
| Test PR-AUC | 0.7509 |
| Test ROC-AUC | 0.9688 |
| Bootstrap 95% CI for test PR-AUC | [0.640, 0.862] |
| Rolling mean test PR-AUC | 0.7795 ± 0.0863 |

This branch isolates the LDA experiment. The shared pipeline and model code are intact; model-specific metadata lives in `model_configs/lda.json`.

~~~powershell
git switch model/lda
git pull --ff-only origin model/lda
~~~
