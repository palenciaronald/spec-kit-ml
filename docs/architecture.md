# Proposed architecture

[Explore the 17 workflow tasks, owners and evidence](workflows.md#workflow-map)

## Harness overview

The experiment loop connects business decisions with evidence. The architect proposes approaches. The engine checks feasibility, keeps each attempt on record and returns results to the experiment designer. A project may conclude with a model, a rule, a request for better data or a reasoned decision to stop.

```mermaid
flowchart TB
    U[User and decision owner] --> A
    subgraph A[1. Interaction and specification]
      A1[Spec Kit] --> A2[Profile, requirements and constraints]
      A2 --> A3[Acceptance criteria]
    end
    A --> B
    subgraph B[2. Reasoning and design]
      B1[Problem discovery] --> B2[Data assessment]
      B2 --> B3[Alternatives and hypotheses]
    end
    B --> C
    subgraph C[3. Orchestration]
      C1[Agent and skill selection] --> C2[Task graph]
      C3[State, permissions and budget] --> C2
    end
    C --> D
    subgraph D[4. Composable ML capabilities]
      D1[Supervised and unsupervised learning]
      D2[Semi-supervised and self-supervised learning]
      D3[Networks, transfer and reinforcement learning]
      D4[Statistics, optimization and ensembles]
    end
    D --> E
    subgraph E[5. Experiment loop]
      E1[Protocol and baseline] --> E2[Execution and tracking]
      E2 --> E3[Comparison and error analysis]
      E3 -->|New compatible hypothesis| E1
    end
    E --> F
    subgraph F[6. Validation and governance]
      F1[Scientific and business review] --> F2[Gates and approval]
    end
    F -->|Question changes| B
    F -->|Candidate approved| G
    subgraph G[7. Operations cycle]
      G1[Packaging and deployment] --> G2[Monitoring and recovery]
      G2 --> G3[Retirement]
    end
    G2 -->|Investigate degradation| B
```

### What crosses each boundary

| Transition | Evidence passed on | Potential blocker |
|---|---|---|
| Specification → design | Decision, deadline, obligations and permissions | Unclear who will act or when |
| Design → orchestration | [Assessment and alternatives](vision.md), hypotheses and conditions | Data incompatible with the decision |
| Orchestration → capabilities | [Versioned graph](workflows.md), contracts, quotas and [roles](catalog.md) | Missing dependency, denied access or insufficient budget |
| Capabilities → experimentation | Candidates, transformations and reproducible protocol | Improper label access or incompatible folds |
| Experimentation → review | [Results, rejected options and uncertainty](experimentation.md) | Incomparable results or missing evidence |
| Review → operations | Version, approval, destination and recovery | Approved version has changed |
| Operations → design | Batches, alerts, late labels and context changes | An unexplained alert needs investigation |

### Three independent decisions about one solution

1. **How to approach the problem.** Decide whether to predict, segment, learn representations, optimize an action or gather more information.
2. **How to execute.** Choose agents, skills and a local or remote environment. The adapter translates tasks for that environment and returns comparable evidence.
3. **Who receives the deliverables.** A technical assessment prioritizes the brief and oral defense. Research requires more experimental detail. Production adds operations, recovery and ownership.

For example, local research might show that an ordinal model suffices. A technical assessment can reuse the protocol to produce a notebook and explain the choice. Deploying on Databricks adds parity checks, permissions and monitoring. Review affected requirements after a profile change before reusing evidence.

### Cross-cutting controls

```mermaid
flowchart LR
    S[Constitution and active spec] --> O[Orchestrator]
    O --> A[Agents and skills]
    A --> X[Isolated execution]
    X --> R[Artifacts and metrics]
    R --> Q[Independent checks]
    Q -->|GO| P[Next phase]
    Q -->|REVIEW| O
    Q -->|NO-GO| H[Block and request human review]
    O <--> M[Project and execution memory]
    R --> M
    M --> Q
```

Enforce restrictions at execution time. For example, the researcher receives a development view and the final evaluator receives limited access to the holdout set. Exposure history survives session changes and dataset subdivisions.

## Separation of responsibilities

- **Spec Kit ML** uses a preset for the constitution and templates, an extension for commands and workflows for shared processes. Consider distribution as a bundle. Design references include [Spec Kit](https://github.github.com/spec-kit/index.html), [presets](https://github.com/github/spec-kit/blob/main/docs/presets/overview.md) and the [ML discussion](https://github.com/github/spec-kit/issues/528).
- **The skill library** contains verifiable procedures independent of the AI client. Study [RD-Agent](https://github.com/microsoft/RD-Agent) for experimentation and [OpenRSI](https://github.com/FrontisAI/OpenRSI) for evaluation.
- **The engine** controls sessions, authorization, data, execution and tests. A production orchestrator such as Airflow can run ingestion, dbt validation, scoring, label intake, monitoring and retraining. The harness handles hypothesis selection and review.

## Lifecycle

```mermaid
flowchart TD
  A[Objective and constraints] --> B[Data and contracts]
  B --> C[Proposals and experimental design]
  C --> D[Baseline]
  D --> E[Experiment branches]
  E --> F[Evaluation and error analysis]
  F -->|New hypothesis| C
  F --> G[Independent review]
  G --> H[Packaging and approval]
  H --> I[Deployment and monitoring]
  I -->|Confirmed degradation| C
  I --> J[Retirement]
```

Each node declares dependencies, inputs, outputs, execution identity, permissions, limits, retry policy and gates. Run independent branches within the global quota. Invalidate descendants when data, code or protocol changes. Resume from valid evidence without repeating external effects.

## Contracts and memory

| Object | Minimum fields | Candidate storage |
|---|---|---|
| Project | Profile, constraints, active spec, revision | YAML and Markdown |
| Dataset | Version, hash, origin, schema, roles, exposure, split_id | Local catalog, Parquet, DuckDB, optional DVC |
| Experiment | ID, parent, hypothesis, change, data, folds, code, environment, effective parameters, seed, budget, metrics, artifacts, failure | MLflow and local manifest |
| Verdict | gate_id, version, status, evidence, findings, severity, action, reviewer | Validated JSON |
| Decision | Alternatives, rationale, assumptions, consequences | Versioned Markdown |
| Session | Project, phase, dependencies, attempts, usage, blockers, next step | SQLite |
| Promotion | Candidate identity and hash, registered version, destination, approver, validity and previous version | Registry and audit log |

In a downstream project, each spec may produce spec.md, business-case.md, data-contract.yaml, data-assessment.md, experiment-design.yaml, evaluation-policy.yaml, risk-assessment.md, plan.md, tasks.md, experiments/, decisions/, checklists/, model-card.md and monitoring-plan.yaml. Version references to private data while keeping the data outside the repository.

## Experiment engine

Consider a hypothetical EXP-007, a child of EXP-004. Add only geographic features on dataset v1.2 and split-001. Allow up to 20 attempts or 30 minutes. Accept an increase of at least 0.01 in quadratic weighted kappa with no increase in business cost. Evaluate by cross-validation without test access. Record failures too. Stop on reaching the target, exhausting the budget, failing to improve under the protocol or encountering a blocker.

## Interface and technology

Evaluate Python, uv, Typer, Pydantic, SQLite, Pandera, scikit-learn, Optuna, MLflow, Docker, pytest, Ruff and GitHub Actions. Group training, accelerator and orchestration dependencies into optional extras. Choose cloud adapters per project.

Proposed `specml` commands and their `/ml.*` equivalents cover init, discover, frame, assess, profile, contract, reason, propose, specify, plan, design, baseline, experiment, compare, evaluate, audit, review, package, promote, deploy, monitor, retrain, report, deliver, resume and run. The run command applies the same controls as each individual step.

L0 recommends. L1 produces specifications and code. L2 runs local tests. L3 iterates within budget. L4 operates approved destinations with authorization. The engine checks permissions and isolation before running tools.

## Execution adapters

The engine retains control of decisions, permissions and budget. The adapter resolves data, prepares tasks and returns evidence. The [Databricks adapter](../specs/024-databricks/spec.md) would use Lakeflow Jobs, MLflow and Unity Catalog. Assign one operational orchestrator per task to avoid duplicate executions across Airflow and Databricks.
