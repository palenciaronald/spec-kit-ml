---
name: semi-supervised-pipeline
description: Use unknown training examples without turning them into ground truth.
---

## Inputs and permissions

Read observed and unknown row identifiers, authorized folds, pseudo-label acceptance policy and the supervised comparator. Use read-only evidence from the authorized run. Ask the parent to perform any approved computation within its budget. Keep the holdout sealed.

## Procedure

1. Start with a supervised fit on observed training rows. Separate unlabeled training rows from validation and test populations by entity and time.
2. Within each fold, record the teacher, confidence rule, seed, iteration cap, accepted counts by class and stopping reason. Keep inferred targets and their provenance separate from original labels.
3. Compare gains over the same supervised learner on identical observed validation rows. Investigate class collapse, selection bias and concentration of pseudo-labels in a small segment.

## Acceptance

Return the candidate, pseudo-label lineage, coverage and comparison. NO-GO for using evaluation rows to teach the model or treating pseudo-labels as observed outcomes. Route unresolved reliability to label-quality-validation. Cite relative artifact paths, identify gaps as REVIEW and state the next action.
