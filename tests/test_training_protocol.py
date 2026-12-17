"""Regression tests for the training/evaluation protocol."""

import numpy as np
import pytest

from train_pipeline import metrics, slugify


def test_metrics_report_attack_and_normal_class_performance():
    result = metrics(
        y_true=[0, 0, 1, 1],
        y_pred=[0, 1, 1, 1],
        y_score=[0.1, 0.7, 0.8, 0.9],
    )

    assert result["cm"] == [[1, 1], [0, 2]]
    assert result["precision"] == pytest.approx(2 / 3)
    assert result["recall"] == pytest.approx(1.0)
    assert result["specificity"] == pytest.approx(0.5)
    assert result["fpr"] == pytest.approx(0.5)
    assert result["fnr"] == pytest.approx(0.0)
    assert 0.0 <= result["pr_auc"] <= 1.0
    assert 0.0 <= result["average_precision"] <= 1.0
    assert -1.0 <= result["mcc"] <= 1.0


def test_metrics_require_both_classes_for_valid_rates():
    with pytest.raises(ValueError, match="both normal"):
        metrics([1, 1], [1, 1], [0.8, 0.9])


def test_metrics_reject_non_finite_scores():
    with pytest.raises(ValueError, match="finite"):
        metrics([0, 1], [0, 1], [0.1, np.inf])


def test_slugify_is_stable_for_model_artifact_names():
    assert slugify("One-Class SVM") == "one_class_svm"
