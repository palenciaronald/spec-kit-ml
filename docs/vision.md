# From open questions to testable alternatives

## A key design distinction

Supervised learning, deep learning and ensembles answer different questions. The first describes the signal guiding learning, the second identifies a family of techniques and the third describes how to combine predictions. An encoder can learn from unlabeled text, undergo fine-tuning on labeled examples and supply a signal to an ensemble that also uses boosting.

The solution architect and problem framer start together. They deliver a recommendation, alternatives, testable assumptions and evidence that could change the choice. Users can correct the interpretation before spending training resources.

```mermaid
flowchart TD
    A[Open problem] --> B[Decision, actor and time of action]
    B --> C[Source and label inventory]
    C --> D[Constraints, budget and resources]
    D --> E{Enough evidence to experiment?}
    E -->|Missing evidence| F[Request data or clarification]
    F --> C
    E -->|Yes| G[Compare viable approaches]
    G --> H[Rules, statistics and optimization]
    G --> I[Supervised]
    G --> J[Unsupervised]
    G --> K[Semi-supervised and self-supervised]
    H --> L[Design individual and hybrid candidates]
    I --> L
    J --> L
    K --> L
    L --> M[Assess networks, transfer and other families]
    M --> N[Prioritized portfolio and rejection criteria]
    N --> O[Experiment plan or justified decision to stop]
```

### Questions that change the approach

| Initial observation | Decision it informs | Preliminary check |
|---|---|---|
| Labels are plentiful | Establish a supervised baseline | Prediction-time availability, representativeness and delay |
| Only a fraction have labels | Compare supervised learning, pseudo-labeling and active learning | Review bias and validation on real labels |
| The goal is grouping without labels | Assess segmentation or representations | Stability and distinct action per group |
| The question is which intervention works | Consider causal design or a controlled experiment | Treatment, outcome and comparability |
| Images, audio or text are available | Compare transfer learning with simple baselines | Usage rights, signal, memory and latency |
| Actions affect future observations | Consider sequential policies and simulation | Testable environment and action limits |
| A rule already meets the objective | Estimate incremental value of experimentation | Total cost and risk of changing the rule |

## Phase zero

1. Identify who acts, when, with what information and which outcome they expect to change. Distinguish prediction, causal intervention, description and optimization.
2. Inventory sources, modalities, independent units, temporal coverage, representativeness, missing values, duplicates, labels and selection mechanisms. Record unknowns and decisions that depend on resolving them.
3. Assess CPU, GPU, memory, time, budget, latency, explainability, privacy and permissions. Estimate whether improving labels would yield more value than training another model.
4. Include the current process and statistical methods among the alternatives. For each approach record requirements, supporting evidence, risks, cost, rejection criterion and the next inexpensive experiment.
5. Build a hypothesis graph. Prioritize by information value, feasibility and cost. Request clarification when a material decision lacks support. Recommend a course of action and explain rejected alternatives with verifiable reasons.

## Composable dimensions

| Axis | Options |
|---|---|
| Objective | Describe, predict, generate, decide, optimize |
| Paradigm | Supervised, unsupervised, semi-supervised, self-supervised, reinforcement learning |
| Modality | Tabular, text, image, audio, time, graph, multimodal |
| Task | Binary, multiclass or ordinal classification, regression, segmentation, anomaly detection, ranking, forecasting, recommendation |
| Family | Statistical, probabilistic, linear, kernel, trees, boosting, neural networks, foundation models |
| Training | From scratch, transfer, fine-tuning, pseudo-labeling, active learning |
| Combination | Voting, bagging, weighted averages, stacking, blending, cascades, mixture of experts |
| Operations | Offline, batch, streaming, real time, edge |

Deep learning spans several paradigms. Assess effective sample size, modality, signal, label quality, available pretrained models, permissions and compute. Avoid universal row-count thresholds.

## Hypothetical fraud example

Of two million transactions, 30,000 underwent review, giving 1.5% label coverage. First investigate why reviewers selected those transactions. If reviews focused on prior alerts, population-level performance estimates require additional validation. Unreviewed transactions retain unknown status.

| Approach | Hypothesis and condition |
|---|---|
| Rules, logistic regression and boosting | Estimate expected loss given actual review capacity |
| Isolation Forest and autoencoder | Detect rare patterns and estimate their utility on a reviewed sample |
| Semi-supervised learning | Use pseudo-labels only in training and compare on independent real labels |
| Graphs | Require relationships available at decision time |
| Active learning | Prioritize informative reviews and preserve an independent sample |
| Stacking | Combine signals if errors are complementary and latency permits |

## Ordinal pricing example

Compare rules, an ordinal model and boosting. Test sanitized text embeddings and geographic clusters fitted within each fold. Try stacking with out-of-fold predictions, calibrate and estimate the cost of referring uncertain cases for review. Keep the simple solution if incremental gains fail to justify operating costs.

## Initial fraud assessment

| Field | Initial interpretation |
|---|---|
| Objective | Reduce expected losses under limited review capacity |
| Volume | 2,000,000 transactions, 30,000 labeled and 1,970,000 unreviewed |
| Coverage | 1.5% labeled. Population fraud prevalence remains unknown |
| Modalities | Tabular and temporal sequences. Graphs depend on historical relationships being available |
| Unknowns | Review selection, time to final label, costs, daily capacity and latency |
| First action | Reconstruct current policy and design an independent evaluation sample |

### Illustrative portfolio before training

| ID | Approach | Priority and relative cost | Reason to proceed or stop |
|---|---|---|---|
| EXP-001 | Current rules | High, very low | Quantify baseline and review volume |
| EXP-002 | Logistic regression | High, low | Measure linear signal and interpretability |
| EXP-003 | LightGBM | High, low | Assess interactions under the same protocol |
| EXP-004 | Isolation Forest | High, low | Seek complementary alerts suitable for review |
| EXP-005 | Pseudo-labels | Medium, medium | Continue if results improve on real labels reserved for validation |
| EXP-006 | Autoencoder | Medium, medium | Compare representations with cheaper alternatives |
| EXP-007 | Stacking | Medium, medium | Requires out-of-fold predictions and complementary errors |
| EXP-008 | Graph neural network | Conditional, high | Reject if relationships appear after the decision |

If the reviewed sample covers only previous alerts, the first milestone is estimating selection bias. Until representative evidence becomes available, metrics from this subset describe only reviewed cases. The [dynamic graph](workflows.md) can open a labeling branch and suspend population-level comparisons.
