---
name: supervised-pipeline
description: Design or inspect a supervised candidate under the approved baseline and split policy.
---

## Inputs and permissions

Read the frozen design, observed training labels, fold manifest and candidate configuration. Use read-only evidence from the authorized run. Ask the parent to perform any approved computation within its budget. Keep the holdout sealed.

## Procedure

1. Match the loss and score to the task. Keep outcomes marked unknown out of supervised targets. For imbalanced classification, record prevalence and the positive class.
2. Specify fold-local preprocessing, resampling and model fitting. Confine tuning to an inner training split or use fixed parameters. Compare against a simple policy on identical validation rows.
3. Inspect score orientation, row keys, training seeds and fold-specific fit counts. Preserve failed fits and note any segments absent from a fold.

## Acceptance

Return candidate identity, effective parameters, out-of-fold evidence and limitations. Give NO-GO for labels inferred from missingness, globally fitted transforms or training rows mixed into validation. Hand accepted scores to cross-validation. Cite relative artifact paths, identify gaps as REVIEW and state the next action.
