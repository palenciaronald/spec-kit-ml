---
description: Run the local Spec Kit ML demonstration and inspect evidence.
---
Read AGENTS.md and constitution.md. Run the prerequisite check from
workflows/ml/workflow.yml and read the resolved spec, plan and tasks.
If they do not cover the synthetic demonstration, stop and explain the mismatch.
Follow the pipeline-orchestrator contract in agents/roles.json.
Run `specify workflow run workflows/ml/workflow.yml` from the project root.
Report the run ID, test failures, blocked work, and the relative evidence paths.
Do not infer scientific approval from workflow success or access external data.
