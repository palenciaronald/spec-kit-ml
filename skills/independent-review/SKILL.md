---
name: independent-review
description: Audit an exact candidate and issue a traceable scientific verdict independently of authorship.
---

## Inputs and permissions

Read the author and reviewer identities, frozen protocol, artifact inventory, requirement matrix, exposure log and prior blockers. Use read-only evidence from the authorized run. Ask the parent to perform any approved computation within its budget. Do not open raw test data or deploy.

## Procedure

1. Verify the reviewer was independent of candidate preparation and selection. If independence is missing, request a separate reviewer and leave the verdict pending. A role name alone is insufficient evidence.
2. Trace requirements through tasks and runs to artifact identities. Challenge leakage, unsupported metrics, unreported failures, inconsistent splits, budget overruns and critical segment regressions.
3. Separate resolved findings from pending actions. Require new evidence and reevaluation to lift an existing blocker. Never use a passing test suite or a previous candidate's verdict as approval.

## Acceptance

Return reviewer identity, candidate digest, protocol version, findings with severity, verdict and required evidence. A confirmed integrity breach is NO-GO. GO requires complete evidence and verified independence. Scientific review never grants deployment permission. Cite relative artifact paths, identify gaps as REVIEW and state the next action.
