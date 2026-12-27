---
name: cluster-stability
description: Determine whether a segmentation persists under a specified perturbation and remains usable.
---

## Inputs and permissions

Read observation keys, reference assignments, perturbed assignments, seed and a definition of practical usefulness. Use read-only evidence from the authorized run. Ask the parent to perform any approved computation within its budget. Keep the holdout sealed.

## Procedure

1. Define the sensitivity test before examining outcomes. Record perturbation size, sample overlap, refit procedure and which parameters stay fixed.
2. Match the same observations by key. Compare assignments with a permutation-invariant measure such as adjusted Rand index. Report degenerate solutions and group sizes, including small groups.
3. Examine sensitivity across available repeats, alongside separation and operational feasibility. A single perturbation is a limited check. Silhouette alone cannot establish stability or user value.

## Acceptance

Return matched counts, stability statistic, perturbation settings, sizes and practical caveats. NO-GO for a purported comparison of disjoint populations. Request additional validation if the groups collapse or lack a decision use. Cite relative artifact paths, identify gaps as REVIEW and state the next action.
