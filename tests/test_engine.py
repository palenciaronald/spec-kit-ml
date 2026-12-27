import json

import pytest

from specml.engine import run


def read(root, key):
    return json.loads((root / f"{key}.json").read_text())


def test_proxy_blocks_training(tmp_path):
    assert run(tmp_path, inject=True)["status"] == "NO-GO"
    assert read(tmp_path, "state")["spent"] == 0
    assert not (tmp_path / "rule.json").exists()


def test_recovery_and_integrity(tmp_path):
    resumed = tmp_path / "resume"
    for name in ["supervised", "semi"]:
        with pytest.raises(InterruptedError):
            run(resumed, interrupt=name)
    result = run(resumed)
    assert result["status"] == "REVIEW"
    assert result == run(tmp_path / "clean") == run(resumed)
    assert read(resumed, "state")["spent"] == 7
    assert read(resumed, "audit")["exact_proxies"] == []
    folds = read(resumed, "splits")
    assert sorted(i for fold in folds["validation_positions"] for i in fold) == list(
        range(len(folds["reviewed_rows"]))
    )
    assert sum(read(resumed, "segmentation")["group_sizes"]) == 160
    with pytest.raises(ValueError, match="Protocol"):
        run(resumed, seed=43)
    (resumed / "rule.json").unlink()
    with pytest.raises(ValueError, match="Missing"):
        run(resumed)


def test_quota(tmp_path):
    for _ in range(2):
        with pytest.raises(ValueError, match="Budget"):
            run(tmp_path, budget=1)
        assert read(tmp_path, "state")["spent"] == 1
