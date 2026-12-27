# Experiment loop tasks

- [X] T001 Persist the business case and frozen protocol before training.
- [X] T002 Bound the validation loop, retain trial lineage and score the frozen choice.
- [X] T003 Verify replay, integrity, budget, scoring parity and notebook execution.

The local command `uv run --locked specml iterate --output .runs/iteration` stopped after three tied validation costs of 160. The frozen test cost was 160 versus 170 for the baseline. Replay returned the stored result. The suite passed 32 tests including the report cell as Python, without a Jupyter kernel. Ruff passed. See [guide](../../docs/data-product.md).
