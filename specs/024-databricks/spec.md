# 024 · Databricks integration

Initial status · Proposed, linked to 007, 008, 016, 018, and 023.

## Objective

Enable projects to use Databricks for data, training, evaluation, and batch operations. Choose the delivery profile and learning strategy independently of the execution environment. A technical assessment can run locally and produce a Databricks deployment plan for review.

## Proposed contract

| Capability | Adapter responsibility |
|---|---|
| Discovery | Check identity, permissions, catalog, schema, compute, and limits before execution. Report unavailable capabilities. |
| Data | Resolve Unity Catalog references and pin the versions of input Delta tables. Keep rows within the authorized environment. |
| Planning | Map the harness graph to Lakeflow Jobs tasks using Declarative Automation Bundles. Separate development and production. |
| Execution | Submit, query, cancel, and resume work using a persistent identifier. Avoid duplicate training after a connection loss. |
| Evidence | Link the spec, commit, dataset, splits, Job run, MLflow run, metrics, and artifacts. |
| Registry | Register the candidate in Models in Unity Catalog. Bind approval to the fully qualified name, version, and destination. Retain the previous version for rollback. |
| Operations | Score a batch with a pinned version, verify parity, and emit monitoring metrics. Consider Model Serving as a later extension. |

## First verifiable delivery

1. Generate a local training and scoring plan using synthetic data. Planning requires no credentials and creates no resources.
2. Use a simulated client to test insufficient permissions, retry, cancellation, and approval for a different version. Block remote execution when the project disables cloud access.
3. In an authorized development workspace, validate the bundle, run a bounded Job, and retrieve evidence from MLflow. Compare predictions against local results using the protocol's tolerance.
4. Simulate concurrent promotion and a scoring failure. Verify that scoring uses the approved version and that rollback restores the previous one.

## Boundaries

Manage authentication outside the repository. Keep tokens and private rows out of prompts, manifests, and logs. Require destination authorization and a budget before deployment. When Unity Catalog is unavailable, identify the blocked capabilities. Keep local execution functional without installing the Databricks SDK.

## Official references

- [Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/)
- [Model lifecycle in Unity Catalog](https://docs.databricks.com/aws/en/machine-learning/manage-model-lifecycle/)

[Roadmap](../README.md) · [Quality gates](../../docs/evaluation.md)
