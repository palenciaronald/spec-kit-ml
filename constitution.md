# Initial Spec Kit ML constitution

1. **Decision and value.** Document the user, decision, intervention, cost of error and current alternative. Accept a simple rule, a recommendation to collect data or a decision to stop the project as valid outcomes.
2. **Scientific integrity.** Agree on hypotheses, unit of analysis, metrics and protocol before comparing candidates. Isolate entities, time periods and duplicates as appropriate. Fit transformations on the training portion of each fold. Record every exposure of the test set. Subdivisions of an observed split inherit its exposure history.
3. **Comparability.** Maintain a baseline and common splits for comparable tasks. State uncertainty, segments, conditions and assumptions. Justify additional complexity with evidence.
4. **Reproducibility.** Identify data, code, environment, seeds, effective configuration, models and metrics. Declare sources of nondeterminism and tolerances. Verify execution in a clean environment.
5. **Governance.** Isolate original data and secrets, minimize access and enforce budgets outside the agent. Respect each brief's restrictions, including AI use and disclosure. Bind approvals to the exact artifact and destination.
6. **Evidence.** Trace the requirement, task, run, artifact and decision. REVIEW requires correction or clarification. NO-GO blocks dependent work. The orchestrator cannot change the verdict without new evidence and reevaluation.
7. **Operations.** Share inference logic across interfaces. Verify parity, degradation, traceability and recovery. Assign responsibility for monitoring and retirement.
8. **Evolution.** Version policies. When a spec changes the protocol, record the impact, update contracts and repeat affected checks. Review changes to the harness itself against regression cases.
