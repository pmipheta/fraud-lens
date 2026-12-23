"""Collect held-out test metrics for every one of the 11 fraud models."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

import numpy as np

from fraud_ml.calibrate import fit_calibrators
from fraud_ml.config import ARTIFACTS, REPORTS, REVIEW_COST
from fraud_ml.metrics import best_cost_threshold, binary_metrics, calibration_metrics, cost_summary
from fraud_ml.model_zoo import LABELS


def main() -> int:
    report = json.loads((REPORTS / "training_metrics.json").read_text(encoding="utf-8"))
    rolling = json.loads((REPORTS / "rolling_backtest.json").read_text(encoding="utf-8"))
    bootstrap = json.loads((REPORTS / "bootstrap_ci.json").read_text(encoding="utf-8"))
    z = np.load(ARTIFACTS / "model_predictions.npz"); p = np.load(ARTIFACTS / "predictions.npz")
    y_val = z["y_val"]; y_test = z["y_test"]; amounts_val = p["amounts_val"]; amounts_test = p["amounts_test"]
    names = list(report["validation_models"]); rows = []
    for name in names:
        raw_val = z[f"val__{name}"]; raw_test = z[f"test__{name}"]
        cals = fit_calibrators(raw_val, y_val); cal_name = cals["chosen"]; calibrator = cals[cal_name]
        val_p = calibrator.predict(raw_val); test_p = calibrator.predict(raw_test)
        threshold, val_cost = best_cost_threshold(y_val, amounts_val, val_p, review_cost=REVIEW_COST)
        b = binary_metrics(y_test, test_p, threshold); c = cost_summary(y_test, amounts_test, test_p, threshold, REVIEW_COST)
        cal = calibration_metrics(y_test, test_p)
        boot = bootstrap["model_pr_auc_bootstrap"]["models"][name]; roll = rolling["summary"][name]
        rows.append({"model": name, "label": LABELS.get(name, name), "role": "champion" if name == report["best_model"] else "candidate",
                     "calibration": cal_name, "threshold": round(float(threshold), 6),
                     "validation_pr_auc": report["validation_models"][name]["pr_auc"], "validation_roc_auc": report["validation_models"][name]["roc_auc"],
                     "validation_cost": val_cost["total_cost"], "test_pr_auc": report["test_models"][name]["pr_auc"], "test_roc_auc": report["test_models"][name]["roc_auc"],
                     "test_precision": b["precision"], "test_recall": b["recall"], "test_f1": b["f1"], "test_fpr": b["fpr"],
                     "true_positives": b["tp"], "false_positives": b["fp"], "false_negatives": b["fn"], "true_negatives": b["tn"],
                     "flagged": c["flagged"], "test_cost": c["total_cost"], "missed_fraud_amount": c["missed_fraud_amount"], "review_cost_total": c["review_cost_total"],
                     "test_brier": cal["brier"], "test_ece_10bin": cal["ece_10bin"], "test_log_loss": cal["log_loss"],
                     "bootstrap_ci_low": boot["ci_low"], "bootstrap_ci_high": boot["ci_high"], "rolling_mean_test_pr_auc": roll["mean_test_pr_auc"], "rolling_std_test_pr_auc": roll["std_test_pr_auc"]})
    rows.sort(key=lambda r: r["validation_pr_auc"], reverse=True)
    report_out = {"description": "All 11 ULB fraud models evaluated on the same chronological test set. Each threshold is selected on validation by exact cost minimisation at $5 review cost; test set is only evaluated after selection.",
                  "dataset": "ULB credit card fraud detection, chronological 70/15/15, test 42,722 rows with 52 frauds", "review_cost_usd": REVIEW_COST,
                  "selection_metric": "validation PR-AUC", "models": rows}
    (REPORTS / "all_model_test_metrics.json").write_text(json.dumps(report_out, indent=2) + "\n", encoding="utf-8")
    fields = list(rows[0])
    with (REPORTS / "all_model_test_metrics.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields); w.writeheader(); w.writerows(rows)
    md = ["# All-model test results", "", "Every one of the 11 models is evaluated here — not only the selected champion. All thresholds are chosen on validation by exact cost minimisation with $5 review cost; the test set is evaluated only after selection.", "",
          "| Rank | Model | Role | Threshold | Test PR-AUC | Test ROC-AUC | Precision | Recall | F1 | FPR | Flagged | Test cost | Brier | ECE |", "| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for i, r in enumerate(rows, 1):
        md.append(f"| {i} | {r['label']} | {r['role']} | {r['threshold']:.4f} | {r['test_pr_auc']:.4f} | {r['test_roc_auc']:.4f} | {r['test_precision']:.3f} | {r['test_recall']:.3f} | {r['test_f1']:.3f} | {r['test_fpr']:.4f} | {r['flagged']} | USD {r['test_cost']:,.2f} | {r['test_brier']:.5f} | {r['test_ece_10bin']:.5f} |")
    md += ["", "Notes:", "", "- Threshold is model-specific: each model is calibrated on validation, then its own validation cost-optimal threshold is selected.", "- Test precision/recall/F1/FPR/cost are computed on 42,722 test transactions (52 frauds).", "- Bootstrap CI and rolling mean are in all_model_test_metrics.json and MODEL_COMPARISON.md.", "- The selected champion is RandomForest by validation PR-AUC; test results were not used for selection.", "", "Machine-readable: reports/all_model_test_metrics.csv · reports/all_model_test_metrics.json", "", "![All model comparison](charts/model_comparison.png)", "", "![All model PR curves](charts/pr_curves_all_models.png)"]
    (REPORTS / "ALL_MODEL_TEST_RESULTS.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("wrote all-model test results for", len(rows), "models")
    for r in rows[:5]: print(r["label"], r["test_pr_auc"], r["test_precision"], r["test_recall"], r["test_cost"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
