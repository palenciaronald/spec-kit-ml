# The experiment loop at the heart of the harness

Each iteration aims to resolve an uncertainty that affects a decision. It may yield a measurable improvement, a rejected hypothesis or a data limitation. Record all three outcomes so another agent can continue without repeating work.

```mermaid
flowchart TD
    A[Read objectives, baseline and prior attempts] --> B[Formulate a falsifiable hypothesis]
    B --> C[Define change, comparison and thresholds]
    C --> D{Valid protocol and sufficient quota?}
    D -->|Correctable| C
    D -->|No resources| Z[Close with limitations and evidence]
    D -->|Yes| E[Run on development data]
    E --> F[Record effective parameters, failures and artifacts]
    F --> G[Compare against baseline and best candidate]
    G --> H[Analyze uncertainty, errors and segments]
    H --> I{Which decision does the evidence support?}
    I -->|Investigate another hypothesis| B
    I -->|Change data or task| J[Reopen phase zero and version protocol]
    I -->|No useful improvement| Z
    I -->|Target met| K[Freeze candidate and decision policy]
    K --> L[Independent review and final evaluation]
    L --> M[Report, verdict and possible promotion]
```

## A full iteration for pricing

The model confuses properties in distant price bands. The hypothesis is that location features available at prediction time reduce these errors. The experiment retains the parent's estimator, folds and cost definition. A simultaneous hyperparameter search would prevent attributing the difference to the proposed change.

```yaml
experiment:
  project: ordinal-housing-demo
  id: EXP-007
  parent: EXP-004
  hypothesis: Location features reduce errors between distant price bands
  changes: [add_location_features]
dataset:
  version: v1.2
  split_id: split-001
evaluation:
  primary_metric: quadratic_weighted_kappa
  secondary_metrics: [macro_f1, business_cost]
  comparison: paired_out_of_fold
budget:
  max_trials: 20
  max_runtime_minutes: 30
acceptance:
  min_primary_improvement: 0.01
  max_business_cost_increase: 0
restrictions:
  allow_test_access: false
```

The numbers are illustrative. Experiment IDs are local to each project. Failed attempts count toward the trial limit and the clock stops the search even if trials remain. A deliberate repetition declares which uncertainty it measures and which seeds it uses.

| Hypothetical result relative to parent | Decision |
|---|---|
| Kappa +0.016 and cost −2% | Passes thresholds. Review stability and segments before selection |
| Kappa +0.021 and cost +3% | Reject under the current protocol. Record which decisions increased cost |
| Kappa +0.004 and stable cost | Keep the parent and document insufficient benefit |
| Missing fold or changed population | Mark comparison invalid. Repair and repeat affected work |

## Engine rules

1. **Propose.** Look up prior work by project, data version, splits, code, effective configuration, seed and protocol. Identify what changes and what stays fixed.
2. **Reserve.** Estimate compute, time, tokens and cost. Deduct other branches' reservations from the available budget. Leave room for validation and delivery.
3. **Execute.** Fit transformations within each fold. Separate hyperparameter tuning from performance measurement for selection where appropriate, for example through nested validation. Record failures, cancellations and actual usage.
4. **Compare.** Use the same population, horizon and unit of analysis. Measure dispersion and uncertainty while respecting groups and time. Distinguish the optimized metric from the impact of the policy that uses predictions.
5. **Explain.** Break down errors by segment and severity. Consider poor labels, missing features, instability and complementarity before adding complexity.
6. **Decide.** Keep, replace, combine, request data or close. Record the reason and discarded evidence. Apply the stopping rules agreed before experimentation.

## When to stop

End the search on reaching the agreed target, exhausting the budget, exceeding predefined patience without material improvement or encountering a methodological blocker. Distinguish “best observed” from “eligible for promotion.” If no option qualifies, retain the baseline and explain which information would justify reopening the case.

Use the held-out test set after freezing the model, calibration, threshold and policy. If results inspire another hypothesis, record exposure and obtain independent evidence for the next confirmation. Human review cannot restore statistical independence.

## Memory and recovery

Each attempt links the spec, parent, hypothesis, graph version, data, environment, command, status, per-fold metrics, artifacts, usage and verdict. On resumption, check the remote execution ID first. Retrieve completed results, wait for active tasks and retry only safe operations. The [dynamic graph](workflows.md) determines which evidence remains valid.
