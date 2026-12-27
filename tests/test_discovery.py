import json
from pathlib import Path

import pytest

from specml.discovery import discover


def test_partial_selection():
    result = discover(json.loads(Path("examples/discovery.json").read_text()))
    assert result == json.loads(Path("examples/decision-brief.json").read_text())
    assert result["labels"]["coverage"] == 0.12
    assert "Selection bias" in result["labels"]["risk"]
    assert result["decision_brief"]["cost_unit"] is None
    assert all(option["cost"] for option in result["alternatives"])
    assert not result["training_authorized"]


@pytest.mark.parametrize("count,route", [(0, "exploratory"), (10, "supervised")])
def test_label_extremes(count, route):
    result = discover({"total": 10, "labeled": count})
    assert result["alternatives"][-1]["route"] == route
    assert result["status"] == "REVIEW"
    assert "Who acts?" in result["questions"]


@pytest.mark.parametrize("n,k", [(0, 0), (1, 2), (3, -1), (3, True)])
def test_invalid_counts(n, k):
    with pytest.raises(ValueError):
        discover({"total": n, "labeled": k})


def test_role_contract():
    role = json.loads(Path("agents/roles.json").read_text())["roles"][
        "business-understanding"
    ]
    assert len(role["skills"]) == 4
    for name in role["skills"]:
        assert f"name: {name}\n" in Path(f"skills/{name}/SKILL.md").read_text()
