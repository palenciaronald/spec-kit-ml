import json
import runpy
import shutil
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
install = runpy.run_path(str(ROOT / "scripts/install_skills.py"))["install"]
CLIENTS = (".agents", ".claude", ".kiro")


@pytest.fixture
def checkout(tmp_path):
    shutil.copytree(ROOT / "skills", tmp_path / "skills")
    (tmp_path / "agents").mkdir()
    shutil.copyfile(ROOT / "agents/roles.json", tmp_path / "agents/roles.json")
    return tmp_path


def test_canonical_skills_and_client_parity(checkout):
    install(checkout)
    install(checkout)
    install(checkout, check=True)
    sources = list((checkout / "skills").glob("*/SKILL.md"))
    assert len(sources) >= 20
    for source in sources:
        _, header, body = source.read_text().split("---", 2)
        fields = yaml.safe_load(header)
        assert fields["name"] == source.parent.name
        assert fields["description"].strip()
        for heading in ["## Inputs and permissions", "## Procedure", "## Acceptance"]:
            assert heading in body
        for client in CLIENTS:
            assert (
                checkout / client / source.relative_to(checkout)
            ).read_bytes() == source.read_bytes()


def test_install_conflicts_are_detected_before_writing(checkout):
    changed = checkout / ".kiro/skills/unsupervised-pipeline/SKILL.md"
    changed.parent.mkdir(parents=True)
    changed.write_text("my edits")
    with pytest.raises(ValueError, match="local edits"):
        install(checkout)
    assert changed.read_text() == "my edits"
    assert not (checkout / ".agents").exists()


def test_validate_sources_and_read_only_check(checkout):
    with pytest.raises(ValueError, match="Missing installed"):
        install(checkout, check=True)
    assert not (checkout / ".agents").exists()
    registry = checkout / "agents/roles.json"
    registry.write_text(json.dumps({"roles": {"test": {"skills": ["unknown"]}}}))
    with pytest.raises(ValueError, match="unknown"):
        install(checkout)


def test_reject_symlinks(checkout):
    (checkout / ".kiro").symlink_to(checkout / "agents", target_is_directory=True)
    with pytest.raises(ValueError, match="Unsafe output"):
        install(checkout)


def test_all_domain_skills_have_owners(checkout):
    roles = json.loads((checkout / "agents/roles.json").read_text())["roles"]
    owned = {name for role in roles.values() for name in role.get("skills", [])}
    canonical = {p.parent.name for p in (checkout / "skills").glob("*/SKILL.md")}
    assert owned == canonical


def test_wrong_skill_identity_fails_before_install(checkout):
    source = checkout / "skills/problem-framing/SKILL.md"
    source.write_text(source.read_text().replace("name: problem-framing", "name: wrong"))
    with pytest.raises(ValueError, match="mismatched skill"):
        install(checkout)
    assert not (checkout / ".agents").exists()
