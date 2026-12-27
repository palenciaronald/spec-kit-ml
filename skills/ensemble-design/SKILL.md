---
name: ensemble-design
description: Test whether compatible candidate errors justify the cost of combining models.
---

## Inputs and permissions

Read the eligible candidate inventory, aligned development predictions, target definition, fold provenance and resource ceiling. Use read-only evidence from the authorized run. Ask the parent to perform any approved computation within its budget. Do not open raw test data or deploy.

## Procedure

1. Match row, class, horizon and score direction. Analyze disagreement and complementary errors against the strongest eligible baseline. Exclude incompatible objectives and unrelated samples.
2. Fix a simple combination rule or propose a meta-model trained exclusively on out-of-fold scores. Evaluate learned combinations on separate validation evidence or properly nested folds.
3. Include the cost of all base branches, score generation, aggregation and handling missing components. Compare with the best individual model under the same protocol.

## Acceptance

Return the component identities, alignment checks, combination rule and incremental cost. Mark in-sample stacking or selection on final test results NO-GO. Prefer a single model if no supported gain offsets the burden. Cite relative artifact paths, identify gaps as REVIEW and state the next action.
