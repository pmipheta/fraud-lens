# Model branches

Each candidate model has its own long-lived branch in addition to the integration branch `develop` and protected production branch `main`.

All model branches share the same pipeline code and the same chronological split; each branch records that model’s own metrics, validation/test comparison, rolling stability and bootstrap confidence interval in `model_configs/<slug>.json` and `docs/model-branches/<slug>.md`.

**Full held-out test results for all 11 models:** [ALL_MODEL_TEST_RESULTS.md](ALL_MODEL_TEST_RESULTS.md) · [CSV](reports/all_model_test_metrics.csv) · [JSON](reports/all_model_test_metrics.json).

The champion on validation is **RandomForest**, but the model branches are isolated experiment tracks and do not auto-deploy. Render deploys `main` only.

## Final merge status

All 11 model branches are merged into `develop` with preserved merge commits, then released through `develop` → `main`. All model branches remain available and are not auto-deleted.

| Rank | Model | Branch | Val PR-AUC | Test PR-AUC | Test ROC-AUC | Role |
| ---: | --- | --- | ---: | ---: | ---: | --- |
| 1 | RandomForest | [model/random-forest](https://github.com/pmipheta/fraud-lens/tree/model/random-forest) | 0.8744 | 0.7794 | 0.9523 | champion |
| 2 | CatBoost | [model/catboost](https://github.com/pmipheta/fraud-lens/tree/model/catboost) | 0.8679 | 0.7573 | 0.9745 | candidate |
| 3 | LightGBM | [model/lightgbm](https://github.com/pmipheta/fraud-lens/tree/model/lightgbm) | 0.8678 | 0.7614 | 0.9776 | candidate |
| 4 | ExtraTrees | [model/extra-trees](https://github.com/pmipheta/fraud-lens/tree/model/extra-trees) | 0.8582 | 0.7695 | 0.9679 | candidate |
| 5 | LDA | [model/lda](https://github.com/pmipheta/fraud-lens/tree/model/lda) | 0.8561 | 0.7509 | 0.9688 | candidate |
| 6 | XGBoost | [model/xgboost](https://github.com/pmipheta/fraud-lens/tree/model/xgboost) | 0.8460 | 0.7627 | 0.9773 | candidate |
| 7 | Logistic Regression | [model/logistic](https://github.com/pmipheta/fraud-lens/tree/model/logistic) | 0.8431 | 0.7150 | 0.9768 | candidate |
| 8 | HistGradientBoosting | [model/hist-gradient-boosting](https://github.com/pmipheta/fraud-lens/tree/model/hist-gradient-boosting) | 0.8374 | 0.7180 | 0.9733 | candidate |
| 9 | SGD Logistic | [model/sgd-logistic](https://github.com/pmipheta/fraud-lens/tree/model/sgd-logistic) | 0.6340 | 0.6461 | 0.9747 | candidate |
| 10 | DecisionTree | [model/decision-tree](https://github.com/pmipheta/fraud-lens/tree/model/decision-tree) | 0.5068 | 0.4308 | 0.8550 | candidate |
| 11 | GaussianNB | [model/gaussian-nb](https://github.com/pmipheta/fraud-lens/tree/model/gaussian-nb) | 0.0500 | 0.0558 | 0.9576 | candidate |

## Working on a model branch

~~~powershell
git fetch origin
git switch model/random-forest
git pull --ff-only origin model/random-forest
~~~

Changes are isolated on that branch. To compare with the shared pipeline, open a pull request from the model branch into `develop`; production changes continue through `develop` → `main`.

## Notes

- All model branches are based on `develop`, merged into the final tree with preserved merge commits, and kept for reference.
- `model/random-forest` contains the selected champion configuration.
- Test metrics are reported once at the frozen chronological test threshold; do not tune on test.
- IEEE-CIS external validation is separate from these ULB model branches.
