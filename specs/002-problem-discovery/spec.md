# 002 · Problem discovery

[Explore the 17 workflow tasks, owners and evidence](../../docs/workflows.md#workflow-map)

**Local implementation** · [Plan](plan.md) · [Tasks](tasks.md) · [Example result](../../examples/decision-brief.json)

## Who handles this?

The [pipeline orchestrator](../../agents/roles.json) hands discovery to
**ml-business-understanding**. This role covers problem framing and initial solution comparison.
The [speckit-ml-discover command](../../extensions/ml/commands/speckit.ml.discover.md)
instructs the parent to resolve the active feature and provide its context.
The read-only agent returns findings to the parent.

| Order | Skill | Expected finding |
|---|---|---|
| 1 | [problem-framing](../../skills/problem-framing/SKILL.md) | Who acts, when, and what they do today |
| 2 | [business-kpi](../../skills/business-kpi/SKILL.md) | Outcome, measurement window and capacity |
| 3 | [cost-matrix](../../skills/cost-matrix/SKILL.md) | Consequences of both errors and missing cost assumptions |
| 4 | [ml-feasibility](../../skills/ml-feasibility/SKILL.md) | Coverage, selection bias, alternatives and next action |

## Scope and acceptance

Produce a decision brief, open questions and a prioritized set of alternatives.
When labels are incomplete, compare alternatives, costs and selection bias before training.
Unknown outcomes must stay unknown. Missing facts become questions. No candidate may train during discovery.

## Try it

```sh
bash scripts/setup.sh 002-problem-discovery
uv run --locked specml discover --input examples/discovery.json
```

In Codex, invoke `$speckit-ml-discover` with the [sample intake](../../examples/discovery.json).
The [Python implementation](../../src/specml/discovery.py) is a separate deterministic
path. It uses a fixed baseline-first priority policy and qualitative costs.
It does not invoke an LLM, execute Markdown, or authorize training.
The next handoff is a human review of open questions before data assessment.

[Tests](../../tests/test_discovery.py) · [Roadmap](../README.md) · [Quality gates](../../docs/evaluation.md)
