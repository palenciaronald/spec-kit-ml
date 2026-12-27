import json

import numpy as np
import pytest
from sklearn.metrics import average_precision_score

from specml.engine import business_validation, fraud, label_quality, run


def test_science_resume_and_fold_boundaries(tmp_path):
    steps = []

    def dispatch(key, execute):
        steps.append(key)
        return execute()

    result = run(tmp_path, neural=True, dispatch=dispatch)
    assert result["status"] == "REVIEW"
    first = steps.copy()
    steps.clear()
    assert result == run(tmp_path, neural=True, dispatch=dispatch)
    assert steps == first
    assert (
        steps.index("neural-evaluation")
        < steps.index("stack")
        < steps.index("evaluation")
    )

    def load(key):
        return json.loads((tmp_path / f"{key}.json").read_text())

    assert load("state")["spent"] == 8
    assert {item["artifact"] for item in result["evidence"]} == {
        f"{k}.json" for k in steps if k != "compliance"
    }
    _, labels, _, truth = fraud(42, False)
    scores = load("neural")
    assert load("neural-evaluation")["average_precision"] == pytest.approx(
        average_precision_score(labels[labels >= 0], scores["oof"])
    )
    assert load("evaluation")["average_precision"]["neural"] == pytest.approx(
        average_precision_score(truth, scores["holdout"])
    )
    assert load("semi")["unknown_rows"] == np.flatnonzero(labels < 0).tolist()
    assert all(
        f["assigned"] + f["unassigned"] == (labels < 0).sum()
        for f in load("label-quality")["folds"]
    )
    assert set(load("business-validation")["outcomes"]) == set(
        load("evaluation")["average_precision"]
    )


def test_disabled_and_capped(tmp_path):
    with pytest.raises(ValueError, match="Budget"):
        run(tmp_path, neural=True, budget=7)
    assert not (tmp_path / "evaluation.json").exists()
    with pytest.raises(ValueError, match="Protocol"):
        run(tmp_path, neural=False)


def test_unknown_labels_are_not_negatives():
    quality = label_quality([[-1, -1], [0, -1]], np.array([1, 0]))
    assert quality["folds"][0]["agreement"] is None
    assert quality["folds"][1]["agreement"] == 0
    assert quality["folds"][1]["missed_positive"] == 1


def test_business_costs_and_ties():
    report = business_validation(
        np.array([0, 1]),
        {"rule": {"holdout": [1, 1]}, "other": {"holdout": [0, 1]}},
        {"capacity": 1, "review_cost": 1, "missed_cost": 10},
    )
    assert report["outcomes"]["rule"]["cost"] == 11
    assert report["outcomes"]["other"]["saving_vs_rule"] == 10
    assert report["status"] == "REVIEW"
