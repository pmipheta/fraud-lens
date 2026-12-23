"""Consistency tests for the all-11-model held-out test results."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_all_model_test_results_contains_every_model():
    report = json.loads((ROOT / "reports" / "training_metrics.json").read_text(encoding="utf-8"))
    rows = json.loads((ROOT / "reports" / "all_model_test_metrics.json").read_text(encoding="utf-8"))["models"]
    assert len(rows) == 11
    assert {r["model"] for r in rows} == set(report["validation_models"])
    champion = [r for r in rows if r["role"] == "champion"]
    assert len(champion) == 1 and champion[0]["model"] == report["best_model"]
    assert champion[0]["test_pr_auc"] == report["test"]["ranking"]["pr_auc"]
    assert champion[0]["test_precision"] == report["test"]["at_cost_threshold"]["precision"]
    for r in rows:
        assert 0 <= r["test_precision"] <= 1 and 0 <= r["test_recall"] <= 1
        assert r["test_cost"] >= 0 and r["threshold"] > 0
