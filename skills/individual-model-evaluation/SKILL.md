---
name: individual-model-evaluation
description: Validate a single candidate against its declared objective, uncertainty and critical segments.
---

## Inputs and permissions

Read candidate identity, versioned metric policy, allowed prediction summaries, independent-unit definition and baseline. Use read-only evidence from the authorized run. Ask the parent to perform any approved computation within its budget. Do not open raw test data or deploy.

## Procedure

1. Check score meaning, class mapping, denominator, exclusions, weights, observation horizon and cohort coverage. Verify that the metric matches the decision, such as precision at review capacity for a fixed queue.
2. Match each claim to its artifact. Report the primary metric, uncertainty using the protocol's independent unit, important segments and error patterns. Distinguish insufficient support from a measured zero.
3. Keep thresholds frozen after validation. Record test exposure and flag any data reuse. For a descriptive task, evaluate utility and stability using its own protocol.

## Acceptance

Return a candidate scorecard with split identifiers, counts, limitations, exposure and source artifacts. Missing metric evidence or a predeclared critical regression is NO-GO for a favorable recommendation. Cite relative artifact paths, identify gaps as REVIEW and state the next action.
