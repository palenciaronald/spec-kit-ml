---
name: data-assessment
description: Assess whether the available data supports a decision without leaking information.
---

## Inputs and permissions

Read the decision brief, source versions, schema, access rules and feature availability timestamps. Use read-only evidence from the authorized run. Ask the parent to perform any approved computation within its budget. Keep the holdout sealed.

## Procedure

1. Establish the independent unit and the time at which each prediction would be made. Count missing keys, duplicates and repeated entities across proposed partitions.
2. Separate observed labels, unknown outcomes and pseudo-labels. Compare reviewed and unreviewed cohorts on variables available before review. Describe the selection rule and any coverage gaps.
3. Look for direct copies of the target, downstream statuses, text proxies, future aggregates and transformations fitted across partitions. Report the scope of each check. An exact-copy scan alone leaves other paths open.

## Acceptance

Return a field-level assessment with counts, exclusions, selection risks and a proposed split boundary. Issue NO-GO for a confirmed proxy, prohibited source or overlap that breaks the intended evaluation. Require removal and a repeated audit before dependent fitting. Cite relative artifact paths, identify gaps as REVIEW and state the next action.
