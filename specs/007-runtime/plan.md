# Implementation plan · Local experiment recovery

**Primary spec** [007 · Runtime](spec.md)

**Scope** [First cross-cutting delivery](../README.md)

**Tasks** [Implementation and validation](tasks.md)

## Decision and scope

Can a reviewer reproduce a recommendation after an interruption, establish which evidence is still valid, and detect a compromised comparison? Test this question with a local Python runner and small, seeded, synthetic fixtures. Use uv to run the project and pytest to exercise the public behavior. Use Spec Kit for the feature specification, plan, and task list. The runtime owns scientific execution and evidence.

Use two scenarios to exercise different graph shapes. Keep the technical assessment profile independent of model selection. For this delivery, use the compliance matrix from [020](../020-delivery/spec.md) to track required outputs. The full suite of presentation materials is outside this iteration.

## Scientific protocol

| Scenario | Decision | Comparison and constraints |
|---|---|---|
| Partially labeled fraud | Which operations should be prioritized for review? | Explain how cases were selected for review. Unreviewed outcomes remain unknown. Compare a rule, supervised learning, anomaly detection, and semi-supervised learning using the same eligible observations. Restrict any population claim to what the selection process supports. |
| Unlabeled segmentation | Are the groups stable and useful enough to investigate? | Accept inputs without a target column. Compare grouping stability under a documented perturbation and describe practical utility. Keep supervised scores out of this decision. |

Before fitting, record the hypothesis, data identity, seed, partition assignment, metrics, resource limit, and stopping rules. Fit transformations on training data within each fold. Restrict pseudo-labeling to training observations and retain label provenance. Evaluate any learned combination on data excluded from its training. Train its meta-model on out-of-fold base predictions only. Compare costs against the best individual candidate. Explain the feasibility and value of deep learning under the available budget.

## Execution and recovery

1. Validate permissions, input contracts, and the split before dispatching work. Inject a target proxy in a separate fixture. A failed integrity check must block descendants and preserve the finding.
2. Reserve resources from a common budget for each eligible branch. Include failed attempts in consumption. Stop when the next reservation would exceed the budget.
3. Persist the identity, dependencies, status, and evidence of each unit of work. Resume only pending work when inputs, protocol, and execution context match. If a change invalidates evidence, invalidate descendants or reject the incompatible run.
4. Generate a compliance matrix linking each requirement to its task, run, artifact, and verdict. Missing evidence prevents approval. REVIEW requires action and NO-GO blocks descendants. Keep independent approval distinct from successful execution.

## Verification

Run these checks from the repository root using a fresh output directory for the first invocation.

```sh
uv run pytest tests/test_engine.py
uv run specml run --output .runs/demo
uv run specml run --output .runs/demo
```

Compare the two runs for duplicated effects and changed resource totals. A completed replay alone cannot demonstrate crash recovery. Interrupt two branches in a separate test, preserve one completed predecessor, and compare resumed evidence with a clean run. Check both clean and contaminated inputs to distinguish false alarms from correct detections.

Record command, environment, outcome, and limitations for each tested behavior. The local checks provide no evidence of remote recovery, production readiness, client parity, or the full acceptance of any linked capability. Keep cloud access, live connectors, deployments, and private data outside this delivery.

## MVP expansion · Seventeen-node execution map

Use a versioned manifest for fixed synthetic computations, domain procedures,
role ownership, dependencies and evidence. Bind the plan to each output directory.
Reject stale contracts. Include optional CPU neural validation, label diagnostics,
a score registry, illustrative business costs and an independent review packet.
Keep scientific approval pending. Do not execute arbitrary shell from the manifest.
