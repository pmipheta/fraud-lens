# All-model test results

Every one of the 11 models is evaluated here — not only the selected champion. All thresholds are chosen on validation by exact cost minimisation with $5 review cost; the test set is evaluated only after selection.

| Rank | Model | Role | Threshold | Test PR-AUC | Test ROC-AUC | Precision | Recall | F1 | FPR | Flagged | Test cost | Brier | ECE |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | RandomForest | champion | 0.1715 | 0.7794 | 0.9523 | 0.830 | 0.750 | 0.788 | 0.0002 | 47 | USD 2,607.40 | 0.00038 | 0.00021 |
| 2 | CatBoost | candidate | 0.0387 | 0.7573 | 0.9745 | 0.513 | 0.750 | 0.609 | 0.0009 | 76 | USD 2,752.40 | 0.00040 | 0.00021 |
| 3 | LightGBM | candidate | 0.0520 | 0.7614 | 0.9776 | 0.542 | 0.750 | 0.629 | 0.0008 | 72 | USD 2,732.40 | 0.00042 | 0.00021 |
| 4 | ExtraTrees | candidate | 0.1709 | 0.7695 | 0.9679 | 0.812 | 0.750 | 0.780 | 0.0002 | 48 | USD 2,612.40 | 0.00038 | 0.00024 |
| 5 | LDA | candidate | 0.9993 | 0.7509 | 0.9688 | 1.000 | 0.462 | 0.632 | 0.0000 | 24 | USD 5,060.24 | 0.00067 | 0.00008 |
| 6 | XGBoost | candidate | 0.0450 | 0.7627 | 0.9773 | 0.565 | 0.750 | 0.645 | 0.0007 | 69 | USD 2,717.40 | 0.00040 | 0.00025 |
| 7 | Logistic | candidate | 0.8712 | 0.7150 | 0.9768 | 0.943 | 0.635 | 0.759 | 0.0001 | 35 | USD 3,244.81 | 0.00045 | 0.00027 |
| 8 | HistGB | candidate | 0.6925 | 0.7180 | 0.9733 | 0.897 | 0.673 | 0.769 | 0.0001 | 39 | USD 2,860.90 | 0.00051 | 0.00034 |
| 9 | SGD Logistic | candidate | 0.2218 | 0.6461 | 0.9747 | 0.429 | 0.750 | 0.545 | 0.0012 | 91 | USD 2,827.40 | 0.00092 | 0.00058 |
| 10 | DecisionTree | candidate | 0.1437 | 0.4308 | 0.8550 | 0.446 | 0.712 | 0.548 | 0.0011 | 83 | USD 3,040.16 | 0.00102 | 0.00104 |
| 11 | GaussianNB | candidate | 0.0501 | 0.0558 | 0.9576 | 0.061 | 0.712 | 0.112 | 0.0134 | 610 | USD 5,574.15 | 0.00117 | 0.00023 |

Notes:

- Threshold is model-specific: each model is calibrated on validation, then its own validation cost-optimal threshold is selected.
- Test precision/recall/F1/FPR/cost are computed on 42,722 test transactions (52 frauds).
- Bootstrap CI and rolling mean are in all_model_test_metrics.json and MODEL_COMPARISON.md.
- The selected champion is RandomForest by validation PR-AUC; test results were not used for selection.

Machine-readable: reports/all_model_test_metrics.csv · reports/all_model_test_metrics.json

![All model comparison](charts/model_comparison.png)

![All model PR curves](charts/pr_curves_all_models.png)
