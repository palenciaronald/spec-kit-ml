---
name: candidate-repository
description: Inventory candidate signals and trace each eligible artifact to its producing run.
---

## Inputs and permissions

Read the run manifest, candidate metadata, evidence digests, split lineage and branch verdicts. Use read-only evidence from the authorized run. Ask the parent to perform any approved computation within its budget. Do not open raw test data or deploy.

## Procedure

1. Index each candidate by run, task, dataset version, split, parameters and code identity. Distinguish prediction-only files from deployable models. Record failures and deferrals without inventing artifacts.
2. Verify the recorded digest and row alignment against the expected population. Separate out-of-fold scores from exposed evaluation predictions. Check that lineage still matches the active protocol.
3. Group candidates by compatible decision, score semantics and sample. Quarantine stale or blocked branches. Preserve original evidence and previous versions.

## Acceptance

Return a candidate inventory with eligibility, paths, hashes, lineage and exclusions. Issue NO-GO for an altered or missing required artifact. Only pass compatible, verified signals to downstream comparisons. Cite relative artifact paths, identify gaps as REVIEW and state the next action.
