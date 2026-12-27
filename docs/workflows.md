# Dynamic workflows and model combinations

The [initial assessment](vision.md) yields alternatives. The orchestrator builds a dependency graph for each plan version. The [experiment loop](experimentation.md) updates the plan between iterations. Each version retains an executable acyclic graph and explains differences from its predecessor.

## Workflow map

Read top to bottom. Each box represents a task. Each arrow means the next task needs evidence from the previous one. The four middle paths are alternatives that can coexist. Only compatible signals for the same decision may be combined. The diagram describes the design. The [executable workflow](../workflows/ml/workflow.yml) checks prerequisites, runs tests and launches the synthetic MVP.

```mermaid
flowchart TD
    A[01 Problem Discovery] --> B[02 Data Assessment] --> C[03 Experimental Design]
    C --> D[04 Supervised Pipeline] --> H[08 Cross-validation]
    C --> E[05 Unsupervised Pipeline] --> I[09 Cluster Stability]
    C --> F[06 Semi-supervised Pipeline] --> J[10 Label Quality Validation]
    C --> G[07 Deep Learning Pipeline] --> K[11 Neural Model Evaluation]
    H --> L[12 Candidate Repository]
    I --> L
    J --> L
    K --> L
    L --> M[13 Ensemble Design]
    L --> N[14 Individual Model Evaluation]
    M --> O[15 Comparative Evaluation]
    N --> O
    O --> P[16 Business Validation] --> Q[17 Independent Review]
    I -. Standalone segmentation .-> P
```

### Trace a task

The [manifest](../workflows/ml/nodes.json) binds each checkpoint to its dependencies, owner and procedure. The [runner](../src/specml/mvp.py) enforces those dependencies in a fixed order. It records computational evidence and prepares handoffs. It does not launch live LLMs or interpret arbitrary Markdown as code.

Run `uv run --locked specml mvp --output .runs/mvp` from the project root. Open `.runs/mvp/trace.json` for actual events and `.runs/mvp/plan.json` for the resolved contracts. Paths below are relative to that output. The reviewer receives a packet and must issue a separate verdict.

| Stage | Responsible role | Domain procedure | Local JSON evidence |
|---|---|---|---|
| [01 problem-discovery](../specs/002-problem-discovery/spec.md) | ml-business-understanding | [problem-framing](../skills/problem-framing/SKILL.md), [business-kpi](../skills/business-kpi/SKILL.md), [cost-matrix](../skills/cost-matrix/SKILL.md), [ml-feasibility](../skills/ml-feasibility/SKILL.md) | `brief.json` |
| [02 data-assessment](../specs/008-data-intelligence/spec.md) | ml-data-understanding | [data-assessment](../skills/data-assessment/SKILL.md) | `experiment/audit.json` |
| [03 experiment-design](../specs/009-experimental-design/spec.md) | ml-experiment-designer | [experiment-design](../skills/experiment-design/SKILL.md) | `experiment/splits.json`, `experiment/rule.json` |
| [04 supervised-pipeline](../specs/010-supervised-learning/spec.md) | ml-supervised-learning | [supervised-pipeline](../skills/supervised-pipeline/SKILL.md) | `experiment/supervised.json` |
| [05 unsupervised-pipeline](../specs/011-unsupervised-learning/spec.md) | ml-unsupervised-learning | [unsupervised-pipeline](../skills/unsupervised-pipeline/SKILL.md) | `experiment/anomaly.json` |
| [06 semi-supervised-pipeline](../specs/012-semi-self-supervised/spec.md) | ml-semi-supervised-learning | [semi-supervised-pipeline](../skills/semi-supervised-pipeline/SKILL.md) | `experiment/semi.json` |
| [07 deep-learning-pipeline](../specs/013-deep-learning/spec.md) | ml-deep-learning | [deep-learning-pipeline](../skills/deep-learning-pipeline/SKILL.md) | `experiment/neural.json` |
| [08 cross-validation](../specs/009-experimental-design/spec.md) | ml-supervised-learning | [cross-validation](../skills/cross-validation/SKILL.md) | `fold-check.json` |
| [09 cluster-stability](../specs/011-unsupervised-learning/spec.md) | ml-unsupervised-learning | [cluster-stability](../skills/cluster-stability/SKILL.md) | `experiment/segmentation.json` |
| [10 label-quality-validation](../specs/012-semi-self-supervised/spec.md) | ml-semi-supervised-learning | [label-quality-validation](../skills/label-quality-validation/SKILL.md) | `experiment/label-quality.json` |
| [11 neural-model-evaluation](../specs/013-deep-learning/spec.md) | ml-deep-learning | [neural-model-evaluation](../skills/neural-model-evaluation/SKILL.md) | `experiment/neural-evaluation.json` |
| [12 candidate-repository](../specs/016-experiment-engine/spec.md) | ml-experiment-tracker | [candidate-repository](../skills/candidate-repository/SKILL.md) | `candidates.json` |
| [13 ensemble-design](../specs/015-ensemble-hybrid/spec.md) | ml-ensemble-engineer | [ensemble-design](../skills/ensemble-design/SKILL.md) | `experiment/stack.json` |
| [14 individual-model-evaluation](../specs/017-evaluation/spec.md) | ml-model-evaluator | [individual-model-evaluation](../skills/individual-model-evaluation/SKILL.md) | `experiment/evaluation.json` |
| [15 comparative-evaluation](../specs/017-evaluation/spec.md) | ml-model-evaluator | [comparative-evaluation](../skills/comparative-evaluation/SKILL.md) | `comparison.json` |
| [16 business-validation](../specs/017-evaluation/spec.md) | ml-evaluation-business | [business-validation](../skills/business-validation/SKILL.md) | `experiment/business-validation.json` |
| [17 independent-review](../specs/017-evaluation/spec.md) | ml-scientific-reviewer | [independent-review](../skills/independent-review/SKILL.md) | `experiment/compliance.json` |

### Follow one prediction

In the [fraud demo](../src/specml/engine.py), follow 04 → 08 → 12 → 13. The supervised branch predicts each reviewed training row using a model fitted without that row. Stacking combines those scores with anomaly, self-training and optional neural scores for the same rows. At 14–15 the runner compares average precision on the same held-out transactions. The segmentation fixture uses different observations. Its stability score never enters the fraud comparison.

See the [spec index](../specs/README.md) for numbered capabilities. Diagram numbers identify tasks within this view only.

Each branch is optional. Boxes represent units of work that may share techniques. A semi-supervised network can occupy a single node. For segmentation, the stability branch may proceed directly to review. To use segments as classifier features, fit clustering within each fold and evaluate the final task. Clustering and classification metrics have different meanings.

## Building and revising the plan

1. Translate requirements into mandatory outputs and identify the tasks that produce them. Declare inputs, permissions, maximum cost, success criterion and recovery strategy per node.
2. Filter capabilities by data available at decision time, labels, compute and permissions. Preserve rejected options and the conditions for reconsidering them.
3. Check that every dependency has a producer, contracts match, the graph is acyclic and budget is available. Run independent branches in parallel only when combined quotas allow it.
4. When new evidence arrives, propose graph changes listing added, removed or invalidated nodes. Preserve the previous version and recheck affected controls.
5. Reuse artifacts whose provenance, inputs, code, environment and protocol remain compatible. Keep invalidated results in the history and exclude them from current selection.

| Observation | Graph change | Retained evidence |
|---|---|---|
| LightGBM yields little improvement and takes too long | Substitute logistic regression or a smaller tree and measure latency | Data, splits and comparable results |
| Two candidates fail on different segments | Add an ensemble test and segment evaluation | Compatible out-of-fold predictions |
| New labels arrive | Version the dataset, review selection and rebuild affected folds | Prior results as background |
| Future information detected | Block descendants, fix features and refit | Audits and verified independent branches |
| GPU quota exhausted | Stop the expensive branch, assess CPU or close | Previously validated candidates |
| Only report formatting changes | Regenerate deliverables | Current models, metrics and verdicts |

## Combination strategies

| Strategy | When to try it | What to check |
|---|---|---|
| Hard voting | Classifiers emit classes | Ties, imbalance and error costs |
| Soft voting or weighted average | Probabilities or values on the same scale | Calibration and weights learned on development data |
| Bagging | High-variance estimators | Stability and cost of multiple models |
| Boosting | Sequential error correction | Overfitting and early stopping |
| Stacking | Complementary signals and sufficient examples | Out-of-fold predictions for the meta-model |
| Blending | A separate split is available for learning the blend | Independence of fitting and subsequent evaluation |
| Mixture of experts | Segments behave differently | Selector performance and coverage by segment |
| Cascade | A cheap model solves easy cases | Tail latency and errors passed to the second model |
| Hybrid | Signals from different paradigms | Temporal availability, scale and incremental contribution |

## Example composition for ordinal prices

```mermaid
flowchart LR
    A[Development properties] --> B[Tabular features]
    A --> C[Text with prices masked]
    A --> D[Location]
    A --> E[Structural attributes]
    D --> H[Geographic clustering per fold]
    H --> F[LightGBM]
    B --> F
    C --> G[Embeddings and neural network]
    E --> I[Ordinal model]
    F --> J[Out-of-fold predictions]
    G --> J
    I --> J
    J --> K[Stacking meta-model]
    K --> L[Independent calibration]
    L --> M[Prediction or human review]
```

For each outer fold, build inner out-of-fold predictions on its training portion. Every row the meta-model receives comes from models trained without that row. Refit base models on the outer training portion to score the outer fold. Reserve independent development data or use additional cross-validation for calibration and threshold selection, keeping the outer evaluation fold untouched.

Compare the ensemble with the best individual candidate under the same evaluation policy. Measure shared errors, segment benefits, calibration, latency, memory and operating costs. Remove each component in turn to estimate its contribution. If the gain fails to justify the cost, record the rejection and keep the individual model.

## Production changes

Experimental selection yields a candidate. Promotion requires identifying the exact version, data, approval and destination. Verify the served version with a control prediction, preserve the previous champion and restore it if verification fails. The [Databricks integration](../specs/024-databricks/spec.md) applies the same contract to remote runs.
