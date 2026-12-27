# Roadmap

Each spec describes a capability and its initial acceptance criteria. Numbers identify capabilities and do not impose an implementation order. Track progress through proposed, designed, implemented, and verified stages. Record evidence separately for each adapter and modality.

## First cross-cutting delivery

Use a synthetic fraud case with partial labels to exercise 001–003, 007–009, 011–012, 015, 017, 019, and 021. Produce a diagnosis, a rule-based baseline, and supervised (010), anomaly detection, and semi-supervised branches. Evaluate a combination using out-of-fold predictions and justify whether deep learning (013) is warranted. Enforce a shared budget (016). Require recovery after interruption, a block on injected leakage, and a compliance matrix (020). Repeat the workflow for unlabeled segmentation to demonstrate that the runtime can work without a target variable.

See the [implementation plan](007-runtime/plan.md) and [task list](007-runtime/tasks.md). This delivery covers selected behaviors from each participating spec. Each full capability requires its own acceptance evidence.

## Development tracks

- Foundations and clients cover 001–007.
- Data, experiments, and evaluation cover 008–017.
- Operations, profiles, and delivery cover 018–020.
- Harness evaluation, continuous improvement, and distribution cover 021–023. Develop regression cases alongside each capability.
- Optional remote execution starts with Databricks in 024.
- Community readiness and contribution guidelines are covered by 025.

## Specifications

- [001 · Foundations](001-foundations/spec.md) — Define precedence among the constitution, policies, profile, and configuration.
- [002 · Problem discovery](002-problem-discovery/spec.md) — Produce a decision brief, open questions, and a prioritized set of alternatives.
- [003 · ML taxonomy](003-ml-taxonomy/spec.md) — Represent modality, task, learning paradigm, model family, and combination strategy separately.
- [004 · Spec Kit integration](004-spec-kit-integration/spec.md) — Create a versioned preset, extension, templates, and workflows.
- [005 · Agents](005-agent-framework/spec.md) — Define responsibilities, permissions, delegation, and context handoff.
- [006 · Skills](006-skills-framework/spec.md) — Discover skills by contract and validate their inputs and outputs.
- [007 · Runtime](007-runtime/spec.md) — Persist the execution graph, events, permissions, quotas, and retries.
- [008 · Data intelligence](008-data-intelligence/spec.md) — Version data sources, perform exploratory data analysis, enforce data contracts, and audit for leakage.
- [009 · Experimental design](009-experimental-design/spec.md) — Specify hypotheses, folds, metrics, budget, and stopping rules.
- [010 · Supervised learning](010-supervised-learning/spec.md) — Compare baselines and candidates for classification, regression, and ranking.
- [011 · Unsupervised learning](011-unsupervised-learning/spec.md) — Cover clustering, anomaly detection, and dimensionality reduction.
- [012 · Semi-supervised and self-supervised learning](012-semi-self-supervised/spec.md) — Manage pseudo-labels, active learning, and pretraining.
- [013 · Deep learning](013-deep-learning/spec.md) — Assess training from scratch and transfer learning against the available resources and data modality.
- [014 · Specialized tasks](014-specialized-learning/spec.md) — Design adapters for time series, graphs, recommendation, optimization, and reinforcement learning.
- [015 · Ensembles and hybrids](015-ensemble-hybrid/spec.md) — Combine signals and analyze whether models make complementary errors.
- [016 · Experiment engine](016-experiment-engine/spec.md) — Record hypotheses, experiment lineage, search history, failures, and resource usage.
- [017 · Evaluation](017-evaluation/spec.md) — Compare technical, statistical, economic, and segment-level evidence.
- [018 · Operations](018-mlops/spec.md) — Package, deploy, monitor, retrain, and retire model versions.
- [019 · Project profiles](019-project-profiles/spec.md) — Separate priorities, permissions, and deliverables from the scientific method.
- [020 · Delivery](020-delivery/spec.md) — Generate notebooks, a model card, a report, architecture documentation, and presentation materials as required by the profile.
- [021 · Harness evaluation](021-harness-evaluation/spec.md) — Build synthetic benchmarks and inject failures.
- [022 · Continuous improvement](022-continuous-improvement/spec.md) — Turn retrospective findings into isolated, versioned proposals.
- [023 · Distribution](023-distribution/spec.md) — Package the CLI, adapters, examples, and optional dependency groups.
- [024 · Databricks](024-databricks/spec.md) — Run and govern projects on Databricks through an optional adapter.
- [025 · Open source community readiness](025-open-source-community/spec.md) — Prepare contribution guides, reporting procedures, and review templates.
