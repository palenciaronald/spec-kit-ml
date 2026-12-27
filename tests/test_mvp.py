import shutil
from pathlib import Path

import pytest

from specml import mvp

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("neural", [True, False])
def test_mvp(tmp_path, neural):
    run = mvp.execute(ROOT, tmp_path, neural)
    assert run["status"] == "REVIEW"
    assert run == mvp.execute(ROOT, tmp_path, neural)
    trace = mvp.load(tmp_path / "trace.json")
    assert len(trace["status"]) == 17
    assert trace["status"]["independent-review"] == "REVIEW"
    assert list(trace["status"].values()).count("SKIPPED") == (0 if neural else 2)
    assert all((tmp_path / e["artifact"]).is_file() for e in trace["events"])
    assert ("neural" in mvp.load(tmp_path / "candidates.json")["scores"]) == neural
    assert mvp.load(tmp_path / "experiment/state.json")["spent"] == (8 if neural else 7)
    with pytest.raises(ValueError, match="contract changed"):
        mvp.execute(ROOT, tmp_path, not neural)


def test_block(tmp_path):
    assert mvp.execute(ROOT, tmp_path, inject=True)["status"] == "NO-GO"
    assert mvp.load(tmp_path / "trace.json")["status"]["ensemble-design"] == "BLOCKED"
    assert not (tmp_path / "experiment/rule.json").exists()


def test_graph(tmp_path):
    shutil.copytree(ROOT / "workflows", tmp_path / "workflows")
    shutil.copytree(ROOT / "agents", tmp_path / "agents")
    path = tmp_path / "workflows/ml/nodes.json"
    graph = mvp.load(path)
    graph[0]["needs"] = ["experiment-design"]
    mvp.engine.save(path, graph)
    with pytest.raises(ValueError, match="cycle"):
        mvp.resolve(tmp_path, True)


def test_incomplete_output(tmp_path, monkeypatch):
    monkeypatch.setattr(mvp, "discover", lambda _: {})
    with pytest.raises(ValueError, match="Incomplete evidence"):
        mvp.execute(ROOT, tmp_path)
    assert not (tmp_path / "experiment").exists()
