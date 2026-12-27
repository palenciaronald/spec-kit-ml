# 015 · Ensembles and hybrids

Initial status · Proposed

## Scope

Combine signals and analyze whether models make complementary errors.

## Initial acceptance criterion

Train the meta-model exclusively on out-of-fold predictions from the training set and compare the ensemble's cost with that of the best individual candidate.

[Roadmap](../README.md) · [Quality gates](../../docs/evaluation.md)

**MVP · ensemble-design** — [ml-ensemble-engineer](../../agents/roles.json) · [Skill](../../skills/ensemble-design/SKILL.md) · [Execution map](../../docs/workflows.md#trace-a-task)
