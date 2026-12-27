# From a business decision to a runnable data product

Use the [native workflow](../workflows/data-product/workflow.yml) in a clean working copy with Specify 1.4.7, the ML preset and a configured coding client. Follow the [setup guide](integration.md) first. In a checkout with preset 0.1.0, inspect local edits before running `specify preset update ml --dev presets/ml`. The original GitHub command definitions remain upstream. The workflow supplies ML-specific arguments, and the preset extends the spec, plan and task templates.

```sh
specify workflow run workflows/data-product/workflow.yml --input 'brief=Synthetic iteration example. Prioritize inspections with 10 percent capacity, one unit per review and ten per missed positive. Use only local synthetic data. Limit search to five trials. Deliver local scoring and a notebook.' --json
```

The first gate pauses before agent calls. Review the workspace and potential client costs. Resume only the current gate using its run ID, for example `specify workflow resume RUN_ID --input start=approve --json`. The next verdict inputs are `proceed` and `build`. Reject a blocked stage. Clarification can require interactive client input. Do not submit private material in workflow arguments or logs.

| Native command | Expected ML contribution |
|---|---|
| constitution | Define durable rules for ownership, scientific evidence, spending and approval. Elicit business questions. |
| specify | Create a feature and capture the decision, current alternative, costs, KPI and constraints. |
| clarify | Resolve timing, units, labels, bias and acceptance criteria with the decision owner. |
| plan | Derive business-case.md, splits, hypotheses, validation, stop rules and inference contract. |
| tasks | Order notebook, feature, training, evaluation, scoring, test and delivery work by dependency. |
| checklist | Review whether requirements are specific and testable. Human reviewers own checklist completion. |
| analyze | Audit consistency across the active product and identify missing evidence before implementation. |
| implement | Execute authorized tasks, run the data product and report failures. |
| analyze again | Trace claims to the resulting code, experiment records, test exposure and outputs. |

This sequence creates a new feature and may edit files. The intended analysis scope is expressed in command inputs. Actual coverage depends on the coding client. The local verification exercised the entry gate and template composition. Live agent stages remain unverified.

## Run the bounded example without a client

```sh
uv run --locked specml iterate --output .runs/iteration
```

The [example](../src/specml/iteration.py) is separate from the 17-stage MVP. It generates 1,000 synthetic rows, fits a scaler and logistic regression on 600, compares regularization settings on 200, then refits the frozen choice on 800. It evaluates the model and baseline together on 200 reserved rows. Each batch reviews its highest-ranked tenth. The first minimum-cost candidate wins ties. Two successive non-improvements stop the search. Use `--budget` from 1 to 5 before starting. Never change the search using the reported test result.

Inspect business-case.json, protocol.json, trials.json, model.json, sample.json, test.json and manifest.json. Open report.ipynb from its output directory. Its cell reads the evidence without training. The notebook is a report, not the EDA notebook requested from a live implementation. Repeating an identical completed run verifies hashes and returns the stored result. An incomplete run requires inspection. Output directories do not enforce global test isolation across copies.

The cost simulation assumes each inspected positive avoids loss. Independent approval and generalization remain open. No external service or deployment is required.
