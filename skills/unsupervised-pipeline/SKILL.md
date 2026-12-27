---
name: unsupervised-pipeline
description: Choose a clustering or anomaly method when reliable targets are unavailable.
---

## Inputs and permissions

Read feature provenance, eligible training rows, intended use, distance assumptions and any split constraints. Use read-only evidence from the authorized run. Ask the parent to perform any approved computation within its budget. Keep the holdout sealed.

## Procedure

1. Distinguish a request for actionable groups from a request for unusual events. Select a representation and document handling of scales, missingness and identifiers.
2. For segmentation, specify candidate resolutions and a repeatable sensitivity check. For anomaly scoring, document which direction indicates rarity and how many cases can be examined.
3. If supplying features to a predictive branch, fit the representation and detector inside each training fold. Never convert rarity into a fraud label. Keep unrelated segmentation fixtures separate.

## Acceptance

Return assignments or oriented scores, fitting population, hyperparameters and validation plan. Issue NO-GO for cross-fold contamination. Send clusters for stability checks and anomaly scores for compatible task-specific evaluation. Cite relative artifact paths, identify gaps as REVIEW and state the next action.
