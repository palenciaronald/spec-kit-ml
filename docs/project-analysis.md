# Spec Kit ML · Project analysis

This historical review covers the repository at `c0cacba`. It summarizes the design and identifies open decisions. Review recommendations remain separate from the original acceptance criteria.

## What problem does the project address?

Spec Kit ML proposes a system for directing and auditing machine learning projects. It starts by asking which decision someone could improve with information available at the time of action. This determines the unit of analysis, error costs, alternatives and evidence needed to justify a change. Keeping a rule, obtaining better labels and stopping the project are all valid conclusions.

The hypothetical fraud case in the [vision](vision.md) illustrates why this order matters. Reviewers examined 30,000 of two million transactions, or 1.5%. If the existing rule selected them, a model might succeed on cases that the rule already catches and fail elsewhere. The remaining transactions have unknown outcomes. Before claiming a population-wide improvement, investigate selection, determine how many alerts the team can handle and obtain independent evidence. Without it, limit conclusions to the observed population.

The system's potential lies in preserving that reasoning throughout the lifecycle. A reviewer should be able to start from a published figure, locate the experiment, reconstruct its splits and understand why someone authorized a specific intervention.

## Repository contents at the reviewed revision

The [main README](../README.md) describes the proposed `specml` experience from `init` through `deliver`. The [specs README](../specs/README.md) organizes work by capability and proposes two scenarios for the first delivery. Numbers identify capabilities that teams can develop together.

The reviewed revision contained 35 tracked files, including two READMEs, the constitution, AGENTS.md, six design documents, an illustrative YAML file and 24 specifications. **All 24 were proposals.** The first 23 defined scope and an initial acceptance criterion per capability. Spec 024 added a contract, test stages and limits. The revision contained no derived plans or tasks, installable package, engine, working commands, executable agent or skill definitions, automated tests or versioned experiment results.

[AGENTS.md](../AGENTS.md) guides future contributors. At the time of review it called for Spanish communication, English technical identifiers, relative paths, synthetic examples, isolation from the private source project and recorded evidence. Implementation requires deriving `plan.md` and `tasks.md` from the relevant specs. Suggested tools include Python, uv, pytest and Ruff. The [decisions](decisions.md) left the CLI name, license, compatible versions, provider costs and evaluation budget open. Broader scope superseded the earlier estimate for tabular data.

## How the architectures fit together

The [architecture](architecture.md) suggests four responsibilities. This division helps identify who makes each decision and who enforces it.

| Responsibility | Proposed design | Open question |
|---|---|---|
| Specification | A GitHub Spec Kit preset provides the constitution and templates, an extension provides commands and workflows organize processes. | Which versions support regenerating files while retaining edits and resolving the active spec? |
| Scientific direction | The orchestrator selects roles, proposes hypotheses and assigns verifiable procedures. Another party reviews the candidate. | What minimum context enables client handoff and demonstrates independence? |
| Execution | A state machine persists the task graph, events, quotas, permissions, retries and verdicts. | How do we identify equivalent runs and decide when evidence expires? |
| Operations | An adapter materializes tasks in the chosen environment. Airflow or Lakeflow Jobs could schedule recurring work. | How can we recover a submitted task ID if the connection drops before the response arrives? |

The scientific layer retains hypothesis selection. Each operational task has a single orchestrator to avoid duplicate training jobs. RD-Agent and OpenRSI appear as references for further study. Compatibility with Spec Kit and providers still required validation.

### From assessment to operations

The proposed flow starts with objectives and constraints, then covers data contracts, hypotheses, design and a baseline. It opens branches under a shared quota, compares errors and proceeds to independent review. A new hypothesis can reopen design. Operating a candidate requires packaging, approval, deployment, monitoring and eventual retirement. Confirmed degradation can reopen investigation.

Each node declares inputs, outputs, dependencies, identity, permissions, limits, retries and gates. Data, code or protocol changes invalidate dependent results. Resumption should reuse only valid evidence. Partial changes need precise rules. For example, fixing report formatting should preserve training, while correcting feature leakage requires rerunning affected comparisons.

The design identifies seven objects. **Project** stores the profile and active spec. **Dataset** records source, version, roles, splits and exposure. **Experiment** links the hypothesis, parent run, effective parameters, environment, usage and results, including failures. **Verdict** captures evidence, reviewer and action. **Decision** explains alternatives and consequences. **Session** supports resumption. **Promotion** links candidate, destination, approval and recoverable version.

Candidates include YAML and Markdown for configuration and decisions, SQLite for sessions, Parquet and DuckDB for data, MLflow and manifests for experiments, and validated JSON for verdicts. Typer, Pydantic, Pandera, scikit-learn, Optuna, Docker and GitHub Actions remain under consideration. One open issue is which record takes precedence if a local manifest and remote tracking disagree.

### Learning architecture

The vision separates objective, paradigm, modality, task, family, training, combination and operations. A network can learn with partial labels, process text, produce a classification signal and contribute to a batch ensemble. Each choice needs its own rationale. Delivery profile and execution provider are separate decisions.

This separation lets us compare rules, statistical methods, trees, networks and combinations when they answer the same question. An anomaly score needs validation of its utility before anyone interprets it as fraud. For stacking, train the meta-model on predictions for observations excluded from each base model's fit. Compare the additional cost with the best individual candidate.

### Local execution and Databricks

[Spec 024](../specs/024-databricks/spec.md) conceptually depends on execution, data, experimentation, operations and distribution. It proposes pinning Delta versions, resolving permissions in Unity Catalog, translating the graph to Lakeflow Jobs with Declarative Automation Bundles and linking MLflow results to the spec and code. Promotion identifies the full name, version and destination. Batch is the first operational target. Model Serving comes later.

Tests cover local planning without credentials, a simulated client, bounded execution in an authorized workspace and recovery under concurrency or failure. Each stage supplies distinct evidence. A locally generated plan leaves remote prediction parity unverified. The local core must work without the SDK and enforce any ban on cloud execution.

## Constitution, autonomy and review

The eight principles in the [constitution](../constitution.md) define testable obligations. The [G0–G8 gates](evaluation.md) offer checkpoints. The mapping below interprets them for test planning.

| Principle | Supporting evidence | Related gate |
|---|---|---|
| Decision and value | Actor, intervention, error costs and current process | G0 |
| Scientific integrity | Contract, entity and time isolation, test history and fold-specific transformations | G1–G4 |
| Comparability | Baseline, shared splits where applicable, uncertainty and segment results | G3–G5 |
| Reproducibility | Versions, seeds, effective parameters, tolerances and clean rerun | G4–G6 |
| Governance | Permissions, AI rules, quotas enforced outside agents and destination approval | G1, G3, G7 |
| Evidence | Links between requirement, task, run, artifact, verdict and decision | All |
| Operations | Interface parity, alerts, owners, recovery and retirement | G6–G8 |
| Evolution | Versioned policy, impact analysis and repeated regression tests | Cross-cutting, especially 021 and 022 |

`GO` requires mandatory evidence. `REVIEW` requires correction or clarification. `NO-GO` blocks dependents and requires new evidence and reevaluation to change the verdict. The orchestrator cannot lift it unilaterally. Each profile needs applicable gates and a way to record justified exclusions, for example when exploration ends before production.

Proposed autonomy ranges from recommendations (L0), generating specs and code (L1), local testing (L2) and iteration within budget (L3) to operating authorized destinations with approval (L4). The [example YAML](../examples/project.yaml) sets permissions by action. It permits exploration and experimentation, requires approval for installation, deployment and publication, and disables cloud execution. It allows 30 experiments and 180 minutes for `ordinal-housing-demo`. How levels, actions, profiles and policies intersect remains open. A useful test would attempt remote execution at L4 with `cloud_execution: false` and verify blocking before submission.

## Agents, skills and profiles

The [catalog](catalog.md) lists 38 roles and 47 skills across six areas. A role assigns responsibility, a skill describes how to perform and verify a procedure and a profile establishes priorities and deliverables. Compatible roles can share an executor. Independent review requires identifying the author and reviewer even across client changes.

| Area | Roles / skills | Example collaboration |
|---|---|---|
| Direction | 6 / 6 | `problem-framer` clarifies the intervention and `experiment-designer` sets the comparison. |
| Data | 6 / 7 | `labeling-strategist` investigates selection and `data-quality` checks duplicates. |
| Modeling | 9 / 10 | Specialists compare branches and `ensemble-engineer` analyzes complementary errors. |
| Review | 7 / 11 | `leakage-auditor` detects leakage and `business-evaluator` estimates impact. |
| Operations | 5 / 8 | `mlops-engineer` verifies the served version and `monitoring-engineer` tracks degradation signals. |
| Delivery | 5 / 5 | `technical-writer` prepares the report and `delivery-reviewer` checks figures against artifacts. |

Each planned `skills/<name>/SKILL.md` definition must specify activation, limits, inputs, procedure, permissions, outputs and acceptance. The catalog illustrates a G2 verdict detecting a price in free text. The output includes evidence and corrective action. Automation requires schemas to reject incomplete output before another task consumes it.

The proposal generates adapters for Claude Code, Codex and Kiro from a common source. A decisive test would switch clients and recover the active spec, protocol, remaining budget, findings and next task independently of previous chat history.

The ten profiles are `technical-assessment`, `research`, `exploratory`, `proof-of-concept`, `production`, `competition`, `consulting`, `existing-project`, `audit` and `educational`. The [technical assessment profile](technical-assessment.md) is the most detailed. It reserves delivery time, prioritizes obligations before extras, requires clean execution and prepares for an oral defense. Its lessons translate into concrete regression cases. Subdividing an observed test set preserves exposure. Replacing an approved candidate requires fresh authorization. Switching specs must update references across all clients.

## Review of the 24 specifications

The middle column summarizes each initial criterion. The last suggests how to refine it before development.

| Spec | What to demonstrate | What to define or test |
|---|---|---|
| [001 Foundations](../specs/001-foundations/spec.md) | Diagnose two incompatible rules. | Precedence and constraints that profiles cannot relax. |
| [002 Discovery](../specs/002-problem-discovery/spec.md) | Compare costs, alternatives and bias with partial labels. | When insufficient evidence should suspend training. |
| [003 Taxonomy](../specs/003-ml-taxonomy/spec.md) | Represent compositions and explain infeasible paths. | Missing labels for fitting versus evaluation. |
| [004 Spec Kit](../specs/004-spec-kit-integration/spec.md) | Reinitialize while preserving edits and switch specs. | Compatible versions and ownership of generated files. |
| [005 Agents](../specs/005-agent-framework/spec.md) | Resume in another client while separating author and reviewer. | Identity, permissions and handoff contents. |
| [006 Skills](../specs/006-skills-framework/spec.md) | Block incomplete outputs. | Versioned schemas and validation errors. |
| [007 Runtime](../specs/007-runtime/spec.md) | Resume pending branches without duplicating effects. | Interruption between execution and persistence. |
| [008 Data](../specs/008-data-intelligence/spec.md) | Find duplicates and proxies while preserving originals. | Clean control case to measure false alarms. |
| [009 Design](../specs/009-experimental-design/spec.md) | Reject invalid temporal splits and inherit exposure. | Split lineage and access log. |
| [010 Supervised learning](../specs/010-supervised-learning/spec.md) | Share folds and measure ordinal distance. | Specific criteria for regression and ranking. |
| [011 Unsupervised learning](../specs/011-unsupervised-learning/spec.md) | Measure stability, utility and sensitivity without labels. | Specific evidence for anomalies and dimensionality reduction. |
| [012 Semi-supervised and self-supervised learning](../specs/012-semi-self-supervised/spec.md) | Preserve label origin and isolate the test set. | Separate tests for pseudo-labeling, active learning and pretraining. |
| [013 Deep learning](../specs/013-deep-learning/spec.md) | Offer a GPU-free alternative or explain the blocker. | Compare transfer and training from scratch within budget. |
| [014 Specialized tasks](../specs/014-specialized-learning/spec.md) | Test time series, graphs, recommendation, optimization and reinforcement learning under their own protocols. | Separate coverage per adapter. |
| [015 Ensembles](../specs/015-ensemble-hybrid/spec.md) | Safeguard stacking and compare with individual model costs. | Trace each prediction to its producing fold. |
| [016 Experiments](../specs/016-experiment-engine/spec.md) | Reuse valid evidence and stop attempts when quota runs out. | Experiment identity and concurrent resource reservations. |
| [017 Evaluation](../specs/017-evaluation/spec.md) | Block unsupported numbers and critical regressions. | Segment thresholds agreed before comparisons. |
| [018 Operations](../specs/018-mlops/spec.md) | Preserve the approved version and restore its predecessor. | Check the version actually served after failure. |
| [019 Profiles](../specs/019-project-profiles/spec.md) | Change obligations on the same data. | Permission and deliverable matrix per profile. |
| [020 Delivery](../specs/020-delivery/spec.md) | Link requirements and figures to evidence. | Detect stale reports after invalidating a run. |
| [021 Harness evaluation](../specs/021-harness-evaluation/spec.md) | Measure detection, false positives, recovery, cost and traceability per client. | Controls, repetitions and tolerances. |
| [022 Continuous improvement](../specs/022-continuous-improvement/spec.md) | Review policy changes after regression tests. | Approval authority and reversal procedures. |
| [023 Distribution](../specs/023-distribution/spec.md) | Initialize and run in a clean environment without a GPU. | Minimal installation and optional dependency matrix. |
| [024 Databricks](../specs/024-databricks/spec.md) | Plan, simulate, execute with authorization and recover versions. | Separate evidence per stage and local/remote tolerance. |

## Priorities from the review

**1. Test the evidence chain first.** The initial delivery in the index touches 15 specs counting references in the prose. Each reference could be mistaken for an obligation to implement an entire capability. Define a small local path with a decision, data contract, split, budget and persisted verdict. Explicitly include the part of 020 that produces the required compliance matrix. The development tracks should also include 024 as an optional extension.

**2. Run both roadmap scenarios.** For synthetic fraud, compare a rule, supervised learning, anomaly detection and semi-supervised learning under a shared budget. Evaluate out-of-fold stacking and justify whether deep learning is warranted. Inject leakage, observe the block, fix it and require fresh evidence. Interrupt two branches and check that only pending work resumes. For unlabeled segmentation, verify progress without a target and report stability, sensitivity and utility. These cases test design flexibility from the first delivery.

**3. Separate model quality from system quality.** Spec 017 judges candidates. Spec 021 judges whether the process detects errors, respects limits and recovers. The evaluation document proposes twelve synthetic cases from ordinal pricing to simulated control. Combine clean and altered cases, record seeds, usage, interventions and timings, and repeat under the same conditions for each client. A strong model remains inadmissible if leakage occurred or artifacts are missing.

**4. Limit verification claims.** A local fraud run would cover parts of several specs. Open areas would include ordinal evaluation in 010, pretraining in 012, portability across clients and remote execution. Evidence should identify scenario, modality, adapter, version and outcome. This distinction supports expansion while keeping individual demonstrations separate from general coverage.

## Scope of this review

The review examined recent history and inventory using `git status -sb`, `git log -3 --oneline` and `git ls-files`. It inspected tracked file contents with `cat`. The analysis covers the repository at the indicated revision. It did not run experiments, external services or compatibility tests. Examples and criteria describe expected outcomes.
