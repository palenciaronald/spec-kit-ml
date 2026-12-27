---
name: label-quality-validation
description: Audit label provenance, review selection and pseudo-label reliability.
---

## Inputs and permissions

Read annotation records, training cohort counts, pseudo-label lineage, split history and approved independent validation summaries. Use read-only evidence from the authorized run. Ask the parent to perform any approved computation within its budget. Keep the holdout sealed.

## Procedure

1. Reconcile observed, unknown and generated label counts by fold and class. Trace disputed labels, revisions and source timestamps. Preserve unknown outcomes as unknown.
2. Compare the review process against the deployment population. Identify selective review and delayed outcomes. Keep conclusions conditional where coverage is biased.
3. Assess generated-label errors only where an independent reference exists. Show denominators and uncertainty by confidence band. Distinguish coverage and confidence from measured correctness.

## Acceptance

Return provenance counts, agreement evidence, selection limitations and a sampling recommendation. NO-GO for self-confirming evaluation or fabricated truth. Without independently checked outcomes, explicitly leave pseudo-label reliability unverified. Cite relative artifact paths, identify gaps as REVIEW and state the next action.
