# Tasks · Local experiment recovery

See the [plan](plan.md) and [runtime acceptance criterion](spec.md). Mark a task complete only when its full result is supported by evidence. Tasks marked `[P]` can proceed independently after the shared contracts are set. Coordinate edits to shared files before merging.

## Phase 1 · Shared contracts

- [ ] T001 Specify the decision, constraints, profile, label roles, and permitted actions for each synthetic fixture in the runtime and exercise conflicting rules in `tests/test_engine.py` (001–003, 019).
- [x] T002 Define the run identity, graph dependencies, seed, split provenance, budget, evidence paths, and recovery semantics for `.runs/demo/` (007–009, 016).
- [x] T003 Add a clean fixture and a target proxy fixture to `tests/test_engine.py`. Check that the second blocks dependent work before fitting and preserves the original inputs (008, 021).

## Phase 2 · Independent scenarios

- [x] T004 [P] Implement the fraud diagnosis and rule baseline. Document selection bias and the limits on population claims in the fraud output (002, 009).
- [ ] T005 [P] Implement target-free segmentation. Record stability, sensitivity, and practical utility under a controlled perturbation in the segmentation output (011).
- [x] T006 [P] Implement persistent branch status, quota enforcement, and resumption in the local runtime. Prevent stale evidence reuse and duplicate effects (007, 016).
- [x] T007 After T004, evaluate supervised, anomaly, and semi-supervised candidates with fold-local fitting. Record the origin of labels and explain whether deep learning is warranted (010–013).
- [x] T008 After T007, compare an out-of-fold combination with the best individual candidate on held-out observations and document the incremental cost (015, 017).

## Phase 3 · Recovery and evidence

- [x] T009 Interrupt two branches in `tests/test_engine.py`. Confirm that valid completed work survives and only pending work runs again. Check that the shared budget persists across restarts and rejects excess attempts (007, 016).
- [x] T010 Change a protocol input and verify rejection or invalidation of stale descendants. Remove a required artifact and verify that a favorable verdict is blocked (007, 017).
- [ ] T011 Produce a compliance matrix for both scenarios under `.runs/demo/`. Link requirements to tasks, runs, artifacts, findings, and verdicts. Record any pending independent review (019–021).
- [ ] T012 Run the [verification commands](plan.md) in a clean environment. Record results, resource usage, limitations, and unresolved checks for each case. Compare recovered outputs against uninterrupted runs within the declared tolerance (021).

## Local verification record

Specify 1.4.7, uv 0.11.19, Python 3.14, macOS arm64, seed 42. The initial sandboxed workflow stopped when uv could not open its default cache. Using a project-local UV_CACHE_DIR resolved this. The first complete workflow was cdb0254e. After lint fixes, the final local command `specify workflow run workflows/ml/workflow.yml --json` completed as 82efe074. Ruff passed and pytest passed four tests including the agent renderer. Joblib fell back to logical CPU counts when system detection was unavailable.

The runner used seven branch-level units, unchanged on replay. Of 700 training rows, 334 had observed labels. Average precision on the independent 200 rows was 0.3253 for the rule, 0.5104 supervised, 0.4886 anomaly, 0.5068 self-training and 0.5244 stacking. Segmentation returned groups of 81 and 79 with stability ARI 0.9503. The injected exact proxy blocked fitting with exit 1. Tests simulated interruption before two branch starts, verified the same evidence as a clean run and rejected changed seeds and missing evidence.

Remaining scope includes policy conflicts, business utility, per-requirement verdicts and review, system-level resource accounting and interruption during writes. See [runner limits](../../examples/engine.md).

A separate temporary checkout of the required sources with a new virtual environment and cached locked dependencies completed the same workflow offline as 618d3858. It also spent seven units.

## MVP expansion

- [X] T013 [P] Add specialist role definitions and verify client adapter parity.
- [X] T014 [P] Add the missing sixteen procedures and verify installation.
- [X] T015 [P] Evaluate a CPU neural branch, label diagnostics and illustrative business costs.
- [X] T016 Resolve all 17 stages to role, skill, dependencies and observed evidence. Reject bad graphs and block dependent work.
- [X] T017 Run the Specify workflow and check recovery, optional branches and a blocked audit.

### MVP verification

Specify 1.4.7 run 46e2118e completed via `specify workflow run workflows/ml/workflow.yml --json`. The local suite passed 29 tests and Ruff. Both installer checks passed for 48 role adapters and 60 skill copies. The isolated setup retained a template edit. The full replay spent eight units. The reduced run skipped both neural stages. The injected target copy stopped at data assessment with NO-GO and blocked the remaining 15 stages.

The [separate review](scientific-review.md) used a byte-identical compliance manifest to the MVP run. The reviewer recommended retaining the simulated rule. The run did not validate live client dispatch, reviewer authentication, concurrency or external systems. The original incomplete tasks above retain their broader acceptance requirements.
