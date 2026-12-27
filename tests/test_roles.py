import json
import runpy
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
install = runpy.run_path(str(ROOT / "scripts/render_agents.py"))["install"]


def test_adapter_parity_and_local_changes(tmp_path):
    source = json.loads((ROOT / "agents/roles.json").read_text())
    assert len(source["roles"]) == 16
    install(tmp_path, source)
    install(tmp_path, source, check=True)
    for role, data in source["roles"].items():
        name = "ml-" + role
        claude = (tmp_path / f".claude/agents/{name}.md").read_text()
        codex = tomllib.loads((tmp_path / f".codex/agents/{name}.toml").read_text())
        kiro = json.loads((tmp_path / f".kiro/agents/{name}.json").read_text())
        assert codex["name"] == kiro["name"] == name
        assert kiro["tools"] == ["read"] and codex["sandbox_mode"] == "read-only"
        references = [f"skills/{skill}/SKILL.md" for skill in data.get("skills", [])]
        for text in (source["contract"], data["instructions"], *references):
            assert text in claude and text in codex["developer_instructions"]
            assert text in kiro["prompt"]
    edited = tmp_path / ".claude/agents/ml-productization.md"
    edited.write_text("local changes")
    with pytest.raises(ValueError):
        install(tmp_path, source)
    assert edited.read_text() == "local changes"


def test_migrate_only_unchanged_legacy_adapters(tmp_path):
    source = json.loads((ROOT / "agents/roles.json").read_text())
    old = json.loads((ROOT / "agents/roles.json").read_text())
    for name in ("business-understanding", "data-understanding", "evaluation-business"):
        old["roles"][name].pop("skills")
    install(tmp_path, old)
    with pytest.raises(ValueError, match="different adapter"):
        install(tmp_path, source, check=True)

    edited = tmp_path / ".kiro/agents/ml-evaluation-business.json"
    original = edited.read_bytes()
    edited.write_bytes(original + b" ")
    with pytest.raises(ValueError, match="different adapter"):
        install(tmp_path, source)
    assert edited.read_bytes() == original + b" "
    earlier = tmp_path / ".claude/agents/ml-data-understanding.md"
    assert "skills/data-assessment/" not in earlier.read_text()

    edited.write_bytes(original)
    install(tmp_path, source)
    install(tmp_path, source, check=True)
    assert "skills/data-assessment/" in earlier.read_text()


def test_reject_symlink_output(tmp_path):
    source = json.loads((ROOT / "agents/roles.json").read_text())
    target = tmp_path / "local"
    target.mkdir()
    (tmp_path / ".claude").symlink_to(target, target_is_directory=True)
    with pytest.raises(ValueError, match="Unsafe output"):
        install(tmp_path, source)
    assert not list(target.iterdir())
