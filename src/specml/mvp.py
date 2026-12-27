"""Resolve the local role graph and guard deterministic experiment checkpoints."""

import argparse
import json
import math
from graphlib import TopologicalSorter
from pathlib import Path

from . import engine
from .discovery import discover


def load(path):
    return json.loads(path.read_text())


REQUIRED = {
    "brief": {"decision_brief", "alternatives", "questions"},
    "audit": {"status", "exact_proxies", "reviewed"},
    "splits": {"reviewed_rows", "validation_positions"},
    "fold-check": {"folds", "reviewed"},
    "segmentation": {"group_sizes", "stability_ari"},
    "label-quality": {"folds", "reference"},
    "neural-evaluation": {"average_precision", "sample"},
    "candidates": {"scores"},
    "stack": {"holdout"},
    "evaluation": {"average_precision", "stack_delta"},
    "comparison": {"stack_delta", "metric"},
    "business-validation": {"policy", "outcomes"},
    "compliance": {"status", "evidence", "run"},
    **{
        k: {"holdout", "oof"}
        for k in ("rule", "supervised", "semi", "neural", "anomaly")
    },
}


def resolve(root, neural):
    nodes = load(root / "workflows/ml/nodes.json")
    roles = load(root / "agents/roles.json")["roles"]
    graph = {n["id"]: n["needs"] for n in nodes}
    if len(graph) != len(nodes) or len(nodes) != 17:
        raise ValueError("Expected 17 distinct MVP nodes")
    if set(TopologicalSorter(graph).static_order()) != set(graph):
        raise ValueError("Unknown dependency")
    keys = [k for n in nodes for k in n["evidence"]]
    if set(keys) != set(REQUIRED) or len(keys) != len(REQUIRED):
        raise ValueError("Missing or duplicate evidence producer")
    for node in nodes:
        key = node["id"]
        skills = roles.get(node["owner"], {}).get("skills", [])
        if not skills or (key != "problem-discovery" and key not in skills):
            raise ValueError(f"Missing owner or skill for {key}")
        node["skills"] = skills if key == "problem-discovery" else [key]
        node["enabled"] = neural or "optional" not in node
        (spec,) = (root / "specs").glob(node["spec"] + "-*/spec.md")
        node["source"] = str(spec.relative_to(root))
        for skill in node["skills"]:
            if not (root / "skills" / skill / "SKILL.md").is_file():
                raise ValueError(f"Missing skill {skill}")
    return nodes


def execute(root, output, neural=True, inject=False, seed=42, budget=None):
    nodes = resolve(root, neural)
    by_key = {k: n for n in nodes for k in n["evidence"]}
    sources = [
        root / "agents/roles.json",
        Path(__file__),
        Path(__file__).with_name("discovery.py"),
        Path(engine.__file__),
        root / "constitution.md",
    ]
    sources += [root / n["source"] for n in nodes]
    sources += [root / "skills" / s / "SKILL.md" for n in nodes for s in n["skills"]]
    contract = {
        "nodes": nodes,
        "seed": seed,
        "inject": inject,
        "budget": budget,
        "hashes": [engine.digest(p.read_bytes()) for p in sources],
    }
    output.mkdir(parents=True, exist_ok=True)
    plan = output / "plan.json"
    if plan.exists():
        if load(plan) != contract:
            raise ValueError("MVP contract changed. Choose a fresh directory.")
    elif any(output.iterdir()):
        raise ValueError("Choose an empty MVP directory.")
    else:
        engine.save(plan, contract)
    run_dir = output / "experiment"
    results = {}
    status = {n["id"]: "WAITING" if n["enabled"] else "SKIPPED" for n in nodes}
    trace = []

    def report():
        engine.save(
            output / "trace.json",
            {
                "status": status,
                "events": trace,
                "mode": "Synthetic computation only. No agent approval.",
            },
        )

    def dispatch(key, compute):
        node = by_key[key]
        name = node["id"]
        if not node["enabled"] or any(
            status[d] not in ("RECORDED", "SKIPPED") for d in node["needs"]
        ):
            raise ValueError(f"Unsatisfied dependency for {name}")
        try:
            value = compute()
            if not isinstance(value, dict) or not REQUIRED[key].issubset(value):
                raise ValueError(f"Incomplete evidence for {key}")
        except Exception:
            status[name] = "FAILED"
            report()
            raise
        results[key] = value
        if all(k in results for k in node["evidence"]):
            status[name] = "RECORDED"
        if key == "compliance":
            status[name] = "REVIEW"
        if value.get("status") == "NO-GO":
            status[name] = "NO-GO"
            for pending, stage in status.items():
                if stage == "WAITING":
                    status[pending] = "BLOCKED"
        trace.append(
            {
                "node": name,
                "owner": "ml-" + node["owner"],
                "skills": node["skills"],
                "artifact": f"experiment/{key}.json"
                if key not in ("brief", "fold-check", "candidates", "comparison")
                else f"{key}.json",
            }
        )
        report()
        return value

    def record(key, value):
        path = output / f"{key}.json"
        if path.exists() and load(path) != value:
            raise ValueError(f"Altered evidence: {key}")
        engine.save(path, value)
        return value

    _, labels, _, _ = engine.fraud(seed, inject)
    intake = {
        "owner": "Synthetic review team",
        "decision": "Select transactions to inspect",
        "baseline": "Current alert rule",
        "kpi": "Loss under a fixed review policy",
        "total": len(labels),
        "labeled": int((labels >= 0).sum()),
        "selection": "Higher review probability for positive first feature",
        "false_positive": "Unnecessary review",
        "false_negative": "Missed loss",
        "cost_unit": "Illustrative units only",
    }
    dispatch("brief", lambda: record("brief", discover(intake)))

    def check_folds():
        split = results["splits"]
        n = len(split["reviewed_rows"])
        positions = [i for fold in split["validation_positions"] for i in fold]
        if (
            sorted(positions) != list(range(n))
            or len(results["supervised"]["oof"]) != n
        ):
            raise ValueError("Incomplete out-of-fold coverage")
        return record(
            "fold-check", {"reviewed": n, "folds": len(split["validation_positions"])}
        )

    def registry():
        entries = {}
        for key in ["rule", "supervised", "anomaly", "semi"] + (
            ["neural"] if neural else []
        ):
            scores = results[key]["oof"]
            if len(scores) != len(results["splits"]["reviewed_rows"]) or not all(
                map(math.isfinite, scores)
            ):
                raise ValueError(f"Invalid out-of-fold scores: {key}")
            path = run_dir / f"{key}.json"
            entries[key] = {
                "path": str(path.relative_to(output)),
                "sha256": engine.digest(path.read_bytes()),
            }
        return record(
            "candidates", {"scores": entries, "excluded": "Standalone segmentation"}
        )

    def hook(key, compute):
        if key == "stack":
            dispatch("candidates", registry)
        value = dispatch(key, compute)
        if key == "supervised":
            dispatch("fold-check", check_folds)
        if key == "evaluation":
            dispatch(
                "comparison",
                lambda: record(
                    "comparison",
                    {
                        "stack_delta": value["stack_delta"],
                        "metric": "average precision",
                        "promotion_allowed": False,
                    },
                ),
            )
        return value

    verdict = engine.run(
        run_dir, seed=seed, inject=inject, neural=neural, budget=budget, dispatch=hook
    )
    if "WAITING" in status.values():
        raise ValueError("Incomplete MVP")
    return verdict


def cli(argv):
    parser = argparse.ArgumentParser(prog="specml mvp")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--no-neural", action="store_true")
    parser.add_argument("--inject-leakage", action="store_true")
    parser.add_argument("--budget", type=int)
    args = parser.parse_args(argv)
    try:
        verdict = execute(
            Path.cwd(),
            args.output,
            not args.no_neural,
            args.inject_leakage,
            budget=args.budget,
        )
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(args.output / "trace.json", verdict["status"])
    return int(verdict["status"] == "NO-GO")
