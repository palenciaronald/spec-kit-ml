---
name: neural-model-evaluation
description: Evaluate a frozen neural checkpoint against a comparable simpler candidate.
---

## Inputs and permissions

Read checkpoint identity, training curves, preprocessing versions, eligible validation scores and deployment limits. Use read-only evidence from the authorized run. Ask the parent to perform any approved computation within its budget. Do not open raw test data or deploy.

## Procedure

1. If the neural branch was deferred, report that dependency and stop. Otherwise confirm that checkpoint selection used development data and that inference uses the frozen model with training-only augmentation disabled.
2. Compare the primary score, dispersion, calibration where applicable, and weak segments with the same baseline rows. Investigate diverging loss curves and variation between seeds.
3. Record device, batch size, preprocessing, warmup and latency distribution for measured costs. Distinguish estimates from measurements. Include peak memory and any unsupported device requirements.

## Acceptance

Return a checkpoint-specific comparison, operating cost and decision rationale. NO-GO if selection used the final test or the checkpoint differs from its run. Require evidence of incremental utility before recommending the added cost. Cite relative artifact paths, identify gaps as REVIEW and state the next action.
