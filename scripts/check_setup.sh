#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
trial=$(mktemp -d)
echo "Isolated setup check in $trial"
cp -R skills agents scripts presets extensions specs constitution.md "$trial/"
cd "$trial"
bash scripts/setup.sh 007-runtime
echo 'Local edit' >> .specify/templates/spec-template.md
bash scripts/setup.sh 025-open-source-community | grep '025-open-source-community'
bash scripts/setup.sh 007-runtime | grep '007-runtime'
python3 scripts/render_agents.py --check
template=$(bash .specify/scripts/bash/resolve-template.sh spec-template)
grep -F 'Local edit' <<< "$template"
grep -F 'Scientific acceptance' <<< "$template"
