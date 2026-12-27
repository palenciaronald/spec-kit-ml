# Local Spec Kit integration

Use a fresh checkout with Bash, Python 3.11+, uv and GitHub Specify CLI 1.4.7 on PATH. This is the version tested locally. Run `specify version` before setup. Installation of dependencies may require network access. The experiments use synthetic data.

```sh
bash scripts/setup.sh 007-runtime
uv sync --locked
uv run bash .specify/scripts/bash/resolve-template.sh spec-template
specify workflow run workflows/ml/workflow.yml --json
```

Setup initializes the upstream Codex integration if .specify is absent. Use a clean checkout because initial Specify setup merges generated files with the working directory. The script installs a local [preset](../presets/ml/preset.yml) that appends scientific criteria to the upstream template and a local [extension](../extensions/ml/extension.yml) that supplies the Codex skill `$speckit-ml-run`. It copies the root constitution over the untouched upstream placeholder. Reconcile any subsequent constitution differences manually. Use uv for template composition so the Python interpreter has PyYAML.

The upstream command sequence remains available for new work. Use `$speckit-specify`, `$speckit-clarify`, `$speckit-plan`, `$speckit-tasks`, `$speckit-analyze` and `$speckit-implement` as appropriate. The local workflow checks existing artifacts and runs deterministic commands. It does not dispatch an LLM or implement arbitrary tasks from Markdown.

## Select a delivery

Pass the directory name of an existing spec with a plan and tasks to the setup script. It updates the checkout-local .specify/feature.json. Unset SPECIFY_FEATURE before switching to avoid overriding the pointer. Inspect the result with the prerequisite command below. The demo specifically exercises the runtime delivery. Switching features does not change its fixtures.

```sh
bash scripts/setup.sh 025-open-source-community
bash .specify/scripts/bash/check-prerequisites.sh --json --require-tasks
bash scripts/setup.sh 007-runtime
python3 scripts/render_agents.py --check
```

Local generated directories are ignored. Setup preserves installed packages across repeats. After changing extension or preset sources, verify a fresh checkout to avoid testing a stale copy. Use `specify workflow status` with the returned run ID to inspect failures. Reuse the same experiment output directory for recovery.

## Role handoffs

[Canonical roles](../agents/roles.json) generalize six CRISP-DM responsibilities and a pipeline coordinator. The parent passes the prerequisite output and relative evidence paths to each role. Generated adapters live under .codex/agents, .claude/agents and .kiro/agents with an ml- prefix. Generation refuses to replace divergent files. Review local changes before moving those files aside and rerunning the generator.

Business framing and a permitted data inventory can run concurrently. Preparation waits for both. Only independent candidates with separate outputs may run together under a shared quota. An independent evaluator checks frozen results before packaging. Read-only agents return handoffs to the parent, which owns execution and writes. The renderer tests compare shared instructions. Client discovery, delegation and effective permissions require separate live tests.

## Tool boundary

The demonstration uses local shell steps, Specify, uv and Python. Its workflow can execute code with the caller's permissions. Review it before use. Prompts are guidance, not an enforcement boundary. No live connector, MCP server, remote workspace or deployment is configured. Before enabling one, document its purpose, permitted data, read/write scope, credentials provider, budget, approval owner, audit trail and revocation procedure.

## Install discovery

Use `bash scripts/setup.sh 002-problem-discovery`. The ML extension supplies
`$speckit-ml-discover` alongside `$speckit-ml-run`. Setup copies twenty [domain skills](../skills/) to .agents/skills,
.claude/skills and .kiro/skills. The adapters also link directly to the canonical
files. Restart client sessions that cache the skill list.

For installations predating extension 0.2.0, compare extensions/ml with
.specify/extensions/ml and preserve any local changes to generated commands
before running `specify extension add --dev extensions/ml --force`. Then rerun setup.
