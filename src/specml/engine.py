"""Offline scientific smoke test. All data is generated in memory."""

import argparse
import hashlib
import json
import platform
from pathlib import Path

import numpy as np
import sklearn
from sklearn.cluster import KMeans
from sklearn.ensemble import IsolationForest
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    adjusted_rand_score,
    average_precision_score,
    silhouette_score,
)
from sklearn.model_selection import StratifiedKFold
from sklearn.semi_supervised import SelfTrainingClassifier
from threadpoolctl import threadpool_limits


def digest(data):
    return hashlib.sha256(data).hexdigest()


def save(path, value):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n")
    temp.replace(path)


def _fixture(seed, inject):
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(900, 4))
    y = (x[:, 0] + x[:, 1] ** 2 / 2 + rng.normal(size=len(x)) > 2).astype(int)
    # Reserve an independent sample before simulating biased manual reviews.
    reviewed = rng.random(700) < np.where(x[:700, 0] > 0, 0.7, 0.2)
    labels = np.where(reviewed, y[:700], -1)
    if inject:
        x = np.column_stack((x, y))
    return (x[:700], labels, x[700:], y[700:]), y[:700][~reviewed]


def fraud(seed, inject):
    return _fixture(seed, inject)[0]


def branch(name, x, labels, test, splits, seed):
    observed = np.flatnonzero(labels >= 0)
    unknown = np.flatnonzero(labels < 0)
    oof = np.zeros(len(observed))
    predictions = []
    assignments = []
    for train, valid in splits:
        fit = observed[train]
        query = np.vstack((x[observed[valid]], test))
        if name == "rule":
            scores = (query[:, 0] > 1).astype(float)
        elif name == "anomaly":
            model = IsolationForest(n_estimators=32, random_state=seed)
            model.fit(x[np.concatenate((fit, unknown))])
            scores = -model.score_samples(query)
        elif name == "neural":
            from sklearn.neural_network import MLPClassifier
            from sklearn.pipeline import make_pipeline
            from sklearn.preprocessing import StandardScaler

            model = make_pipeline(
                StandardScaler(),
                MLPClassifier(
                    hidden_layer_sizes=(8, 4),
                    random_state=seed,
                    max_iter=250,
                    early_stopping=True,
                ),
            )
            model.fit(x[fit], labels[fit])
            scores = model.predict_proba(query)[:, 1]
        else:
            model = LogisticRegression()
            if name == "semi":
                fit = np.concatenate((fit, unknown))
                model = SelfTrainingClassifier(model, threshold=0.9, max_iter=3)
            model.fit(x[fit], labels[fit])
            scores = model.predict_proba(query)[:, 1]
        if name == "semi":
            # Only the previously unknown rows, in their original order.
            assignments.append(model.transduction_[len(train) :].tolist())
        oof[valid] = scores[: len(valid)]
        predictions.append(scores[len(valid) :])
    result = {"oof": oof.tolist(), "holdout": np.mean(predictions, axis=0).tolist()}
    if assignments:
        result["pseudo_labels"] = assignments
        result["unknown_rows"] = unknown.tolist()
    return result


def label_quality(assignments, hidden):
    """Score simulated pseudo-labels without revealing hidden outcomes to fitting."""
    folds = []
    for predictions in assignments:
        predicted = np.asarray(predictions)
        selected = predicted >= 0
        folds.append(
            {
                "assigned": int(selected.sum()),
                "unassigned": int((~selected).sum()),
                "positive": int((predicted == 1).sum()),
                "missed_positive": int(((predicted == 0) & (hidden == 1)).sum()),
                "agreement": float(np.mean(predicted[selected] == hidden[selected]))
                if selected.any()
                else None,
            }
        )
    return {
        "status": "REVIEW",
        "folds": folds,
        "reference": "Hidden synthetic training outcomes. No holdout labels used.",
        "limits": "Rows recur across folds. Agreement only applies to assigned cases.",
    }


def business_validation(truth, results, policy):
    """Apply a frozen review capacity and synthetic costs to all candidates."""
    outcomes = {}
    for name, result in results.items():
        rows = np.argsort(-np.asarray(result["holdout"]), kind="stable")[
            : policy["capacity"]
        ]
        hit = int(truth[rows].sum())
        missed = int(truth.sum()) - hit
        outcomes[name] = {
            "reviewed": len(rows),
            "caught": hit,
            "missed": missed,
            "cost": len(rows) * policy["review_cost"] + missed * policy["missed_cost"],
        }
    for result in outcomes.values():
        result["saving_vs_rule"] = outcomes["rule"]["cost"] - result["cost"]
    return {
        "status": "REVIEW",
        "policy": policy,
        "outcomes": outcomes,
        "limitations": "Synthetic costs only. Assumes perfect prevention after review. Ties use input order.",
    }


def segment(seed):
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(160, 2)) + np.repeat([[-2, 0], [2, 0]], 80, axis=0)

    def groups(data):
        return KMeans(2, random_state=seed, n_init=5).fit_predict(data)

    labels = groups(x)
    perturbed = groups(x + rng.normal(scale=0.2, size=x.shape))
    return {
        "silhouette": float(silhouette_score(x, labels)),
        "noise_sd": 0.2,
        "stability_ari": float(adjusted_rand_score(labels, perturbed)),
        "group_sizes": np.bincount(labels).tolist(),
        "utility": "Check staffing feasibility from group sizes. No business impact established.",
    }


@threadpool_limits.wrap(limits=1)
def run(
    output,
    seed=42,
    budget=None,
    inject=False,
    interrupt=None,
    neural=False,
    dispatch=None,
):
    if budget is None:
        budget = 8 if neural else 7
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    state_path = output / "state.json"
    protocol = {
        "seed": seed,
        "neural": neural,
        "policy": {"capacity": 20, "review_cost": 1, "missed_cost": 10},
        "budget": budget,
        "inject": inject,
        "python": platform.python_version(),
        "numpy": np.__version__,
        "sklearn": sklearn.__version__,
        "code": digest(Path(__file__).read_bytes()),
    }
    state = {"protocol": protocol, "spent": 0, "artifacts": {}}
    if state_path.exists():
        state = json.loads(state_path.read_text())
        if state["protocol"] != protocol:
            raise ValueError("Protocol changed. Use a new output directory.")
        for key, expected in state["artifacts"].items():
            path = output / (key + ".json")
            if not path.is_file() or digest(path.read_bytes()) != expected:
                raise ValueError("Missing or altered evidence: " + key)
    elif any(output.iterdir()):
        raise ValueError("Choose an empty output directory.")

    def step(key, compute, charge=True):
        if dispatch is None:
            return checkpoint(key, compute, charge)
        return dispatch(key, lambda: checkpoint(key, compute, charge))

    def checkpoint(key, compute, charge):
        path = output / (key + ".json")
        if key in state["artifacts"]:
            return json.loads(path.read_text())
        if key == interrupt:
            raise InterruptedError(key)
        if charge:
            if state["spent"] >= budget:
                raise ValueError("Budget exhausted")
            state["spent"] += 1
            save(state_path, state)
        result = compute()
        save(path, result)
        state["artifacts"][key] = digest(path.read_bytes())
        save(state_path, state)
        return result

    (x, labels, test, truth), hidden = _fixture(seed, inject)
    available = labels >= 0
    targets = labels[available]
    proxies = [
        i for i, col in enumerate(x.T) if np.array_equal(col[available], targets)
    ]
    audit = step(
        "audit",
        lambda: {
            "gate": "G2",
            "status": "NO-GO" if proxies else "REVIEW",
            "exact_proxies": proxies,
            "decision": "Prioritize manual review by risk. No deployment.",
            "reviewed": int(available.sum()),
            "unknown": int((~available).sum()),
            "selection": "Prior alerts favor positive first features. Reviewed folds are biased.",
            "evaluation": "200 independent synthetic rows. No real population claims.",
            "deep_learning": (
                "Opt-in CPU test with three small MLP fits capped at 250 epochs each."
                if neural
                else "Defer given few labels and a low-dimensional CPU baseline."
            ),
        },
        False,
    )
    if audit["status"] == "NO-GO":
        return audit
    splits = list(
        StratifiedKFold(3, shuffle=True, random_state=seed).split(x[available], targets)
    )
    step(
        "splits",
        lambda: {
            "reviewed_rows": np.flatnonzero(available).tolist(),
            "validation_positions": [v.tolist() for _, v in splits],
            "holdout_rows": [700, 900],
        },
        False,
    )
    names = ["rule", "supervised", "anomaly", "semi"]
    if neural:
        names.append("neural")
    results = {}
    for name in names:
        results[name] = step(
            name, lambda name=name: branch(name, x, labels, test, splits, seed)
        )

    step(
        "label-quality",
        lambda: label_quality(results["semi"]["pseudo_labels"], hidden),
        False,
    )

    if neural:
        step(
            "neural-evaluation",
            lambda: {
                "status": "REVIEW",
                "device": "CPU",
                "hidden_layers": [8, 4],
                "fold_models": len(splits),
                "parameters_per_model": (x.shape[1] + 1) * 8 + 9 * 4 + 5,
                "sample": "Out-of-fold reviewed training rows only.",
                "average_precision": float(
                    average_precision_score(targets, results["neural"]["oof"])
                ),
                "delta_vs_supervised": float(
                    average_precision_score(targets, results["neural"]["oof"])
                    - average_precision_score(targets, results["supervised"]["oof"])
                ),
                "limitations": "Three forward passes per transaction. Latency and transfer remain unverified.",
            },
            False,
        )
    step("segmentation", lambda: segment(seed))

    def stack():
        features = np.column_stack([results[k]["oof"] for k in names[1:]])
        holdout = np.column_stack([results[k]["holdout"] for k in names[1:]])
        meta = LogisticRegression().fit(features, targets)
        return {"holdout": meta.predict_proba(holdout)[:, 1].tolist()}

    results["stack"] = step("stack", stack)

    def evaluate():
        scores = {
            k: float(average_precision_score(truth, v["holdout"]))
            for k, v in results.items()
        }
        return {
            "average_precision": scores,
            "test_exposed": True,
            "stack_delta": scores["stack"] - max(scores[k] for k in names),
            "cost": f"Stack requires {len(names) - 1} scoring branches and a meta-model.",
            "limitations": "Descriptive comparison only. No post-test tuning or promotion.",
        }

    step("evaluation", evaluate)
    step(
        "business-validation",
        lambda: business_validation(truth, results, protocol["policy"]),
        False,
    )
    tasks = {
        "audit": "T003",
        "splits": "T002",
        "rule": "T004",
        "segmentation": "T005",
        "supervised": "T007",
        "anomaly": "T007",
        "semi": "T007",
        "label-quality": "T007",
        "stack": "T008",
        "evaluation": "T008",
        "business-validation": "T008",
    }
    if neural:
        tasks.update({"neural": "T007", "neural-evaluation": "T008"})
    return step(
        "compliance",
        lambda: {
            "status": "REVIEW",
            "action": "Independent scientific review required",
            "run": digest(json.dumps(protocol, sort_keys=True).encode()),
            "evidence": [
                {"task": task, "artifact": k + ".json", "sha256": state["artifacts"][k]}
                for k, task in tasks.items()
            ],
        },
        False,
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["run"])
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--seed", default=42, type=int)
    parser.add_argument("--budget", type=int)
    parser.add_argument(
        "--neural",
        action="store_true",
        help="Enable the CPU MLP branch (default budget 8)",
    )
    parser.add_argument("--inject-leakage", action="store_true")
    args = parser.parse_args()
    try:
        result = run(
            args.output, args.seed, args.budget, args.inject_leakage, neural=args.neural
        )
    except ValueError as error:
        parser.error(str(error))
    print(args.output, result["status"])
    return int(result["status"] == "NO-GO")
