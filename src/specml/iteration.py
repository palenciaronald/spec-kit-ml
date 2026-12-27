"""Bounded validation search for a single synthetic data product."""

import argparse
import json
import platform
from pathlib import Path

import numpy as np
import sklearn
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

from .engine import digest, save

GRID = [0.001, 0.01, 0.1, 1, 10]
FILES = ("business-case", "protocol", "trials", "model", "test", "sample")


def score(model, rows):
    z = np.asarray(rows) @ np.asarray(model["weights"]) + model["bias"]
    return 1 / (1 + np.exp(-z))


def cost(y, scores):
    # Review the highest-risk 10%, breaking ties by fixture row order.
    selected = np.argsort(-scores, kind="stable")[: len(y) // 10]
    missed = int(y.sum() - y[selected].sum())
    return len(selected) + 10 * missed


def fit(x, y, c):
    scale = StandardScaler().fit(x)
    params = (
        {"alpha": 1 / c} if "alpha" in LogisticRegression().get_params() else {"C": c}
    )
    lr = LogisticRegression(**params, max_iter=500).fit(scale.transform(x), y)
    weights = lr.coef_[0] / scale.scale_
    return {
        "weights": weights.tolist(),
        "bias": float(lr.intercept_[0] - weights @ scale.mean_),
        "C": c,
    }


def search(x, y, budget):
    trials = []
    best = None
    stale = 0
    for i, c in enumerate(GRID[:budget], 1):
        model = fit(x[:600], y[:600], c)
        loss = cost(y[600:], score(model, x[600:]))
        trials.append(
            {"id": i, "parent": i - 1 or None, "C": c, "validation_cost": loss}
        )
        if best is None or loss < best["validation_cost"]:
            best = trials[-1]
            stale = 0
        else:
            stale += 1
        if stale == 2:
            break
    return {
        "trials": trials,
        "winner": best,
        "stop": "patience" if stale == 2 else "budget",
    }


def run(out, budget=5):
    if not 1 <= budget <= 5:
        raise ValueError("Budget must be 1 through 5")
    protocol = {
        "budget": budget,
        "seed": 103,
        "train": [0, 600],
        "validation": [600, 800],
        "test": [800, 1000],
        "metric": "minimize cost, first wins ties",
        "patience": 2,
        "C": GRID,
        "python": platform.python_version(),
        "numpy": np.__version__,
        "sklearn": sklearn.__version__,
        "code": digest(Path(__file__).read_bytes()),
    }
    out.mkdir(parents=True, exist_ok=True)
    manifest = out / "manifest.json"
    files = [f"{key}.json" for key in FILES] + ["report.ipynb"]

    def hashes():
        return {name: digest((out / name).read_bytes()) for name in files}

    if manifest.exists():
        if (
            json.loads(manifest.read_text()) != hashes()
            or json.loads((out / "protocol.json").read_text()) != protocol
        ):
            raise ValueError(
                "Changed protocol or evidence. Do not reuse this evaluation."
            )
        return json.loads((out / "test.json").read_text())
    if any(out.iterdir()):
        raise ValueError("Incomplete or unrelated run. Inspect before proceeding.")
    save(
        out / "business-case.json",
        {
            "owner": "Synthetic operations team",
            "decision": "Prioritize reviews within a batch",
            "baseline": "Rank by x0",
            "capacity": "10 percent",
            "review_cost": 1,
            "missed_positive_cost": 10,
            "assumption": "Each review prevents loss. Costs are illustrative.",
            "goal": "Lower cost than baseline. Independent approval still required.",
        },
    )
    save(out / "protocol.json", protocol)
    rng = np.random.default_rng(protocol["seed"])
    x = rng.normal(size=(1000, 6))
    y = (x[:, 0] + x[:, 1] * 1.2 + rng.normal(size=1000) > 1.8).astype(int)
    history = search(x[:800], y[:800], budget)
    save(out / "trials.json", history)
    model = fit(x[:800], y[:800], history["winner"]["C"])
    model["features"] = [f"x{i}" for i in range(6)]
    save(out / "model.json", model)
    result = {
        "status": "REVIEW",
        "test_exposed": True,
        "baseline_cost": cost(y[800:], x[800:, 0]),
        "model_cost": cost(y[800:], score(model, x[800:])),
    }
    save(out / "test.json", result)
    save(
        out / "sample.json",
        {"rows": x[:3].tolist(), "scores": score(model, x[:3]).tolist()},
    )
    source = """import json
from pathlib import Path
for name in ('business-case', 'protocol', 'trials', 'test', 'sample'):
    print(name, json.loads(Path(name + '.json').read_text()))
"""
    save(
        out / "report.ipynb",
        {
            "nbformat": 4,
            "nbformat_minor": 5,
            "metadata": {},
            "cells": [
                {
                    "id": "report",
                    "cell_type": "code",
                    "metadata": {},
                    "execution_count": None,
                    "outputs": [],
                    "source": source.splitlines(keepends=True),
                }
            ],
        },
    )
    save(manifest, hashes())
    return result


def cli(argv):
    parser = argparse.ArgumentParser(prog="specml iterate")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--budget", type=int, default=5)
    args = parser.parse_args(argv)
    try:
        print(json.dumps(run(args.output, args.budget)))
    except (ValueError, OSError) as error:
        parser.error(str(error))
