---
name: cross-validation
description: Audit out-of-fold predictions before scoring, ranking or stacking.
---

## Inputs and permissions

Read split membership, row and group identifiers, prediction lineage and preprocessing fit scopes. Use read-only evidence from the authorized run. Ask the parent to perform any approved computation within its budget. Keep the holdout sealed.

## Procedure

1. Reconstruct each training and validation index set. Check group disjointness, applicable time cutoffs, duplicate-family boundaries and treatment of rows excluded by the protocol.
2. Match scores to validation identifiers. For ordinary K-fold require exactly one score per eligible row. For repeats check coverage per repeat and preserve the repeat key.
3. Confirm every learned transform, pseudo-label and tuning decision excludes that fold's validation targets. Summarize fold sizes, class support, primary scores and spread. Flag unsupported folds rather than averaging undefined scores.

## Acceptance

Return a fold audit with coverage, exclusions and score summaries. NO-GO for training overlap or mismatched lineage. Only forward aligned out-of-fold predictions to the ensemble designer. Cite relative artifact paths, identify gaps as REVIEW and state the next action.
