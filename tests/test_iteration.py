import json
import runpy
from pathlib import Path

import numpy as np
import pytest
import yaml

from specml import iteration


def test_iteration(tmp_path, monkeypatch):
    result = iteration.run(tmp_path)

    def read(name):
        return json.loads((tmp_path / name).read_text())

    history = read("trials.json")
    assert history["winner"] == min(
        history["trials"], key=lambda t: t["validation_cost"]
    )
    assert 1 <= len(history["trials"]) <= 5
    sample = read("sample.json")
    np.testing.assert_allclose(
        iteration.score(read("model.json"), sample["rows"]), sample["scores"]
    )
    monkeypatch.chdir(tmp_path)
    cell = tmp_path / "cell.py"
    cell.write_text("".join(read("report.ipynb")["cells"][0]["source"]))
    runpy.run_path(str(cell))
    monkeypatch.setattr(iteration, "fit", lambda *_: pytest.fail("retrained"))
    assert iteration.run(tmp_path) == result
    with pytest.raises(ValueError):
        iteration.run(tmp_path, 1)
    (tmp_path / "test.json").write_text("{}")
    with pytest.raises(ValueError):
        iteration.run(tmp_path)


def test_budget(tmp_path):
    iteration.run(tmp_path, 1)
    assert len(json.loads((tmp_path / "trials.json").read_text())["trials"]) == 1
    with pytest.raises(ValueError):
        iteration.run(tmp_path, 0)


def test_commands():
    steps = yaml.safe_load(Path("workflows/data-product/workflow.yml").read_text())[
        "steps"
    ]
    assert [s["command"].split(".")[1] for s in steps if "command" in s] == [
        "constitution",
        "specify",
        "clarify",
        "plan",
        "tasks",
        "checklist",
        "analyze",
        "implement",
        "analyze",
    ]
    assert steps[-3]["type"] == "gate"
