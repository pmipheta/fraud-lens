# Fraud Lens

**Live:** [Demo](https://fraud-lens-api.onrender.com/demo) · [Test Lab](https://fraud-lens-api.onrender.com/test-lab) · [API docs](https://fraud-lens-api.onrender.com/docs) · [Monitoring](https://fraud-lens-api.onrender.com/monitoring)

**Cost-aware, calibrated credit-card fraud detection — from leakage-safe model selection to a versioned FastAPI service.**

![Fraud Lens product demo](reports/screenshots/fraud_lens.png)

> Portfolio ML system for demonstration, not a real financial decision system. See [Limitations and responsible use](#limitations-and-responsible-use).

## At a glance

- **Problem:** Fraud is only **0.17%** of transactions, so accuracy hides bad models. Optimize for catching fraud at a controlled false-positive and review cost.
- **Data:** ULB Credit Card Fraud Detection — 284,807 European transactions from September 2013 (492 frauds; anonymised V1–V28 PCA features, time and amount). External check: IEEE-CIS.
- **Method:** Chronological 70/15/15 split → 11-model comparison → validation-only Platt calibration and cost threshold → one-time held-out test.
- **Headline result:** Calibrated RandomForest reaches **0.779 test PR-AUC** and reduces modeled cost **57.7%** vs approve-all, while flagging **0.110%** of transactions.
- **Stack:** Python, scikit-learn, CatBoost/LightGBM/XGBoost, SHAP, FastAPI, Docker, SQLite/Postgres, pytest, GitHub Actions.

## Results

Model: RandomForest (200 trees, depth 16) + Platt calibration. Threshold: **0.1715**. Cost assumption: **$5 per review**; a missed fraud loses the transaction amount. Costs below are modeled on held-out test data, not realized savings.

| Metric | Held-out test result |
| --- | ---: |
| PR-AUC | **0.779** (95% bootstrap CI 0.679–0.876) |
| ROC-AUC | 0.952 |
| Precision | 83.0% |
| Recall | 75.0% |
| F1 | 0.788 |
| False-positive rate | 0.019% |
| Transactions flagged | 47 / 42,722 (**0.110%**) |
| Modeled cost | **$2,607.40** vs **$6,168.88** approve-all (**-57.7%**) |

- **Why these metrics:** PR-AUC was used for selection and thresholding because ROC-AUC is misleading under extreme imbalance. GaussianNB, for example, scored 0.958 ROC-AUC but only 0.050 PR-AUC.
- **No decisive model winner:** RandomForest won validation PR-AUC and was selected before test, but a paired bootstrap against LightGBM is inconclusive (+0.018 PR-AUC, 95% CI -0.005 to +0.046). A rolling-origin backtest puts them effectively tied.
- **Calibration:** Platt scaling was fitted on validation only; isotonic regression was rejected because 56 validation frauds produce too few distinct values.
- **Test uncertainty:** The test split has only 52 frauds. Read the [reliability report](reports/RELIABILITY_REPORT.md) before quoting point estimates.

## External validation: IEEE-CIS

On 590,540 IEEE-CIS transactions, the frozen ULB model **did not transfer**: test PR-AUC was 0.040 and recall at the ULB threshold was 0%. The datasets both name columns V1–V28, but they are different features; recalibration cannot repair ranking.

Retraining natively with the same pipeline selected CatBoost and reached **0.179 test PR-AUC** (fraud prevalence 0.035), still far below the ULB result. **The methodology transfers; the model and its absolute performance do not.** Read the full [IEEE-CIS external validation report](reports/IEEE_EXTERNAL_VALIDATION.md).

## Reliability and drift

- **Temporal drift is real.** PSI flags 8 high-drift features on the chronological test split. Removing hour features cuts that to 5 but does not improve rolling PR-AUC; the full model is kept and the result reported.
- **Thresholds are unstable.** The validation-bootstrap 95% threshold range is 0.172–0.567. Recalibrate and re-select thresholds per time window rather than treating 0.1715 as universal.
- **Production implication:** Monitor feature/score drift and precision at review, and refresh labels and models continuously.

More detail: [rolling backtest](reports/ROLLING_BACKTEST.md) · [decision policy stress test](reports/DECISION_POLICY.md) · [drift ablation](reports/DRIFT_ABLATION.md).

## Product and API

FastAPI scoring service with a versioned model bundle (`fraud_risk_v2`), validation contracts, prediction IDs, delayed-label feedback, and persistent monitoring.

- `POST /score` and `POST /batch-score` return calibrated fraud probability and an approve/review decision.
- `POST /feedback` attaches delayed chargeback labels; `/monitoring/summary` reports labeled precision/recall, flagged rate, score p95, and calibration gap.
- Local UI: `/demo` scores a transaction, `/test-lab` runs 12 curated holdout cases, and `/monitoring` shows the feedback dashboard. See the [Test Lab](reports/screenshots/test_lab.png) and [monitoring](reports/screenshots/monitoring.png) screenshots.
- Deployment: Docker, Render Blueprint with Postgres, or Hugging Face Space. API keys, rate limiting, request-size limits, CORS allowlist and request IDs are included. See [DEPLOYMENT.md](DEPLOYMENT.md).

## Quick start

```powershell
python -m pip install -e ".[dev]"
python scripts/download_data.py
python scripts/train.py
uvicorn fraud_ml.service:app --host 127.0.0.1 --port 8020
```

Open http://127.0.0.1:8020/demo for the product UI, or `/docs` for interactive API docs.

Docker alternative:

```powershell
copy .env.example .env    # replace both keys with long random values
docker compose up -d --build
```

Run tests:

```powershell
python -m pytest --cov=fraud_ml --cov-report=term-missing -q
```

CI ([workflow](.github/workflows/ci.yml)) runs Ruff, pytest against a real Postgres 16 service, and a ≥90% coverage gate. Current report: **1,238 tests passing**, **96% line coverage**.

## Repo map

| Path | Contents |
| --- | --- |
| `src/fraud_ml/` | Data and features, metrics, calibration, decision logic, drift, reliability, schemas, monitoring, FastAPI service |
| `scripts/` | Data download, training, evaluation, plots, report generation |
| `tests/` | Leakage, metrics, calibration, API, security, Postgres integration and property tests |
| `models/`, `examples/` | Versioned model bundle and sample transaction JSON |
| `reports/` | Metrics, charts, screenshots and audit reports |

## More detail

- [Model comparison](reports/MODEL_COMPARISON.md) and [all-model held-out results](reports/ALL_MODEL_TEST_RESULTS.md)
- [Reliability and uncertainty](reports/RELIABILITY_REPORT.md) and [rolling backtest](reports/ROLLING_BACKTEST.md)
- [IEEE-CIS external validation](reports/IEEE_EXTERNAL_VALIDATION.md), [decision policy](reports/DECISION_POLICY.md), [drift ablation](reports/DRIFT_ABLATION.md)
- [Model card](MODEL_CARD.md), [model branches](MODEL_BRANCHES.md), [deployment & security](DEPLOYMENT.md), [contributing](CONTRIBUTING.md)

## Limitations and responsible use

- **Portfolio project only.** Not validated for real card authorization, account closure, or adverse action. Human review and fairness audits are required before any real use.
- **Narrow ULB data.** Anonymised 2013 PCA data without merchant, device, customer-history, or chargeback features. Only 52 test frauds, so uncertainty is wide.
- **External validation is modest.** IEEE-CIS used only 33 shared numeric features. The frozen ULB model did not transfer, and native retrain PR-AUC was 0.179.
- **Illustrative cost model.** $5/review and full transaction loss on missed fraud are assumptions. Real deployment needs business-owned cost curves and review capacity constraints.
- **Temporal drift was measured.** Re-evaluate calibration, thresholds, and monitoring continuously.
