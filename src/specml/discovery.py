"""Build a pre-training decision brief from a synthetic intake."""

import json
from pathlib import Path


def discover(data):
    if not isinstance(data, dict):
        raise TypeError("Expected a JSON object")
    total, labeled = data.get("total"), data.get("labeled")
    if (
        type(total) is not int
        or type(labeled) is not int
        or not 0 <= labeled <= total
        or total == 0
    ):
        raise ValueError(
            "Require integer counts with 0 <= labeled <= total and total > 0"
        )
    questions = []

    def field(key, question):
        value = data.get(key)
        if value is None or value == "":
            questions.append(question)
            return None
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Expected text for {key}")
        return value.strip()

    brief = {
        k: field(k, q)
        for k, q in {
            "owner": "Who acts?",
            "decision": "What action changes and when?",
            "baseline": "What is the current process?",
            "kpi": "Which outcome, time horizon and capacity define success?",
            "false_positive": "What does an unnecessary action cost?",
            "false_negative": "What does a missed action cost?",
            "cost_unit": "Which common unit supports the cost comparison?",
        }.items()
    }
    selection = (
        field("selection", "How were observations chosen for labeling?")
        if labeled
        else None
    )
    partial = 0 < labeled < total
    if partial:
        risk = "Selection bias may invalidate population estimates. Unlabeled cases are unknown."
        questions.append(
            "Can an independent sample include cases missed by the current process?"
        )
    elif not labeled:
        risk = "No observed outcomes. Supervised evaluation is blocked."
        questions.append(
            "Can independent labels be obtained or is a descriptive objective sufficient?"
        )
    else:
        risk = (
            "Complete labels do not establish representativeness or temporal validity."
        )
        questions.append(
            "Does the sample represent the decision population at decision time?"
        )
    options = [
        {
            "route": "baseline",
            "cost": "Existing operating effort",
            "reason": "Measure the current process first.",
        },
        {
            "route": "collect-labels" if labeled < total else "audit-sample",
            "cost": "Sampling and reviewer time",
            "reason": risk,
        },
        {
            "route": "supervised" if labeled else "exploratory",
            "cost": "Engineering, validation and monitoring",
            "reason": "Defer until evidence supports the objective.",
        },
    ]
    return {
        "agent": "ml-business-understanding",
        "status": "REVIEW",
        "decision_brief": brief,
        "labels": {"coverage": labeled / total, "selection": selection, "risk": risk},
        "alternatives": options,
        "questions": questions,
        "next_action": questions[0],
        "training_authorized": False,
    }


def cli(argv):
    import argparse

    parser = argparse.ArgumentParser(prog="specml discover")
    parser.add_argument("--input", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        print(json.dumps(discover(json.loads(args.input.read_text())), indent=2))
    except (OSError, TypeError, ValueError) as exc:
        parser.error(str(exc))
