# Spec Kit ML

> [!IMPORTANT]
> **Pre-alpha · Active development.** Commands, workflows and file formats may change frequently, including in ways that break existing projects.

Spec Kit ML extends GitHub Spec Kit to help teams **iterate faster across the machine learning lifecycle and build data products**. Starting with a business decision, teams can prepare data, test hypotheses, compare alternatives and use what they learn to improve the next experiment.

## Ethical commitment and human oversight

Faster iteration gives teams more opportunities to challenge assumptions, catch errors and find better outcomes for the people affected by a decision. We automate repeatable work to support that process. Full automation of the ML lifecycle is outside the project's goals.

**People remain accountable for business decisions.** Decision owners define what success means, assess risks and trade-offs, and decide whether to act on a recommendation. A higher model score alone cannot justify deployment. The [first scientific review](specs/007-runtime/scientific-review.md) illustrates why the team recommended keeping a simple rule even though an ensemble scored higher.

## Current scope

The local prototype covers synthetic fraud detection with partial labels and segmentation without labels. The broader design spans supervised, unsupervised, semi-supervised and self-supervised learning, deep learning and hybrid solutions. Each capability requires independent verification.

[Explore the 17 workflow tasks, owners and evidence](docs/workflows.md#workflow-map)

## Build a data product with native Spec Kit commands

Follow the [data product lifecycle](docs/data-product.md) for constitution, business case, clarification, planning, tasks, checklist, analysis, implementation and post-run audit. Try the bounded synthetic model loop independently with `uv run --locked specml iterate --output .runs/iteration`.

## MVP at a glance

The [execution map](docs/workflows.md#trace-a-task) links 17 stages to the
[16-role catalog](agents/roles.json) and [20 domain skills](skills/).
The [manifest](workflows/ml/nodes.json) constrains a fixed Python runner.
It prepares agent handoffs without launching live clients. Read the
[scientific review](specs/007-runtime/scientific-review.md) before interpreting the scores.

## Find the agent and skills behind a spec

[002 · Problem discovery](specs/002-problem-discovery/spec.md) maps the
[agent](agents/roles.json) to [four domain skills](skills/) and a
[Spec Kit command](extensions/ml/commands/speckit.ml.discover.md).
Inspect the [sample decision brief](examples/decision-brief.json).

```sh
bash scripts/setup.sh 002-problem-discovery
uv run --locked specml discover --input examples/discovery.json
```

## Run the local workflow

From the repository root, follow the [Spec Kit integration guide](docs/integration.md) for prerequisites and setup details. Use the runtime spec for the first demonstration.

```sh
bash scripts/setup.sh 007-runtime
specify workflow run workflows/ml/workflow.yml
```

The [workflow](workflows/ml/workflow.yml) checks the active spec and tasks, runs the test suite and invokes the local experiment runner. Inspect the results in `.runs/mvp` using the [engine guide](examples/engine.md). A successful run demonstrates local behavior. Independent scientific review and production approval remain separate decisions.

## How the harness works

The [experiment loop](docs/experimentation.md) is central to the design. Each iteration should explain what the team learned, what changes and why to continue or stop.

```mermaid
flowchart LR
    A[Initial assessment] --> B[Alternatives]
    B --> C[Dynamic graph]
    C --> D[Experiments]
    D --> E[Error analysis]
    E -->|Change or combine models| C
    E -->|Reframe problem| A
    E -->|Candidate ready| F[Independent review]
    F --> G[Operations and monitoring]
    G -->|New evidence| A
```

The [dynamic workflow design](docs/workflows.md) explains how to replace models, combine signals and determine which results remain valid.

## Reading guide

1. [Vision, reasoning and examples](docs/vision.md)
2. [Architecture and execution contracts](docs/architecture.md)
3. [Catalog of agents, skills and profiles](docs/catalog.md)
4. [Technical assessment profile and reference case](docs/technical-assessment.md)
5. [Harness evaluation](docs/evaluation.md)
6. [Roadmap with 25 specifications](specs/README.md)
7. [Example configuration](examples/project.yaml) and [decision history](docs/decisions.md)
8. [Historical project analysis and open questions](docs/project-analysis.md)

Read the [contribution guide](CONTRIBUTING.md) to get involved. The [constitution](constitution.md) defines shared rules. See [AGENTS.md](AGENTS.md) to continue development with another assistant.

## Proposed project experience

The design calls for each project to keep its configuration and runs in its own workspace. The following sketch illustrates possible `specml` commands beyond the current local runner.

```sh
# Proposed interface for future iterations
specml init --profile technical-assessment
specml propose
specml plan
specml experiment
specml evaluate
specml review
specml deliver
```

A session might begin with “Use this harness for the technical assessment. Read the brief, identify constraints and deliverables, examine the data and propose several strategies before training.” The profile sets priorities and permissions. The initial assessment guides method selection.

## Execution environments

[Databricks](specs/024-databricks/spec.md) is the first proposed remote adapter. Local execution remains independent.
