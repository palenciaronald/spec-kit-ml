# Seventeen-stage MVP

Run from the repository root. Choose a new output directory after any contract change.

```sh
uv run --locked specml mvp --output .runs/mvp
uv run --locked specml mvp --no-neural --output .runs/mvp-light
uv run --locked specml mvp --inject-leakage --output .runs/mvp-block
```

The last command deliberately exits 1. Read plan.json, trace.json, brief.json,
fold-check.json, candidates.json and comparison.json at the output root.
The experiment/ subdirectory contains model scores, the state ledger and
the review packet. RECORDED describes evidence availability only. REVIEW
still requires an independent decision. The synthetic simulation has no
permission to train on customer data or promote any model.

The full path adds an 8/4 CPU MLP and one budget unit to the base runner.
Stacking includes its out-of-fold scores. Pseudo-label validation uses
only hidden synthetic training outcomes. Business validation compares costs
at a fixed capacity of 20 reviews for 200 cases, charging one illustrative
unit per review and ten per missed positive. These choices are fixture assumptions.

## Base runner

From the repository root with uv installed, choose a new directory for each protocol. Use one writer per directory. Do not point the runner at untrusted output files.

```sh
uv run --locked specml run --output .runs/demo
uv run --locked specml run --output .runs/demo
uv run --locked specml run --output .runs/proxy --inject-leakage
```

The first two commands should print REVIEW and exit successfully. The last should print NO-GO and exit 1 before training. The demo is self-contained. It does not load project.yaml, which illustrates a future configuration contract.

## Reading the evidence

1. Inspect audit.json for prior review bias, unknown labels and exact target copies. The detector only checks exact numeric copies. It cannot clear general leakage risks.
2. Use splits.json to reconstruct three stratified folds within the reviewed sample. Validation positions index reviewed_rows. The separate evaluation interval is half-open. Unknown rows participate only in training anomaly and self-training branches.
3. Compare rule, supervised logistic regression, Isolation Forest and semi-supervised logistic regression. Each JSON file contains out-of-fold scores and fold-averaged holdout scores. Logistic stacking uses only the three learned branches' out-of-fold scores for fitting.
4. Read evaluation.json for average precision on 200 synthetic observations. All candidates are fixed before that comparison. This set is now exposed. Do not tune from these scores or claim unbiased performance for the observed winner.
5. Inspect segmentation.json for cluster sizes, silhouette and stability after a noise perturbation. The fixture uses two clusters and no target. Staffing utility remains a hypothesis.
6. Check compliance.json for the task-to-artifact mapping and pending independent review. state.json records protocol, digests and spending. A budget unit covers a complete branch, stacking, segmentation or evaluation. Seven units cover this graph. Units are not an estimate of money or CPU time.

The command verifies existing evidence before reuse. Changed code, seeds, budgets or tracked environment versions require another output path. An interrupted in-progress step can consume a reservation without producing output. Only checkpoint-boundary recovery is tested. The local runner has no concurrent lock, external effects, model registry, automatic deployment or independent approval mechanism.
