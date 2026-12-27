#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
feature=${1:?Pass an existing feature directory name under specs}
[[ $feature =~ ^[0-9]{3}-[a-z0-9-]+$ ]] || exit 2
for doc in spec plan tasks; do
  test -s "specs/$feature/$doc.md" || { echo "Missing $feature/$doc.md" >&2; exit 2; }
done
if [[ ! -d .specify ]]; then
  specify init --here --non-interactive --integration codex --script sh --force
fi
test -f .specify/integration.json
python3 - <<'PY'
import hashlib, json, pathlib
p = pathlib.Path(".specify/memory/constitution.md")
data = pathlib.Path("constitution.md").read_bytes()
if p.is_symlink():
    raise SystemExit("Review the constitution symlink first")
if p.exists() and p.read_bytes() != data:
    meta = json.loads(p.with_name(".constitution-template.json").read_text())
    if hashlib.sha256(p.read_bytes()).hexdigest() != meta["sha256"]:
        raise SystemExit("Local constitution differs. Reconcile it with constitution.md first.")
if not p.exists() or p.read_bytes() != data:
    p.write_bytes(data)
PY
test -d .specify/presets/ml || specify preset add --dev presets/ml
test -d .specify/extensions/ml || specify extension add --dev extensions/ml
test -s .agents/skills/speckit-ml-run/SKILL.md
test -s .agents/skills/speckit-ml-discover/SKILL.md || {
  echo "Review local extension changes and refresh extensions/ml as documented." >&2
  exit 1
}
python3 scripts/render_agents.py
python3 scripts/install_skills.py
printf '{"feature_directory":"specs/%s"}\n' "$feature" > .specify/feature.json
bash .specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
