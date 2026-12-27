# Scientific review · science-v2

**REVIEW — retain the rule for this simulation.** No learned candidate improved the stated decision cost. No model selection, promotion or deployment is approved.

- Run (protocol SHA-256) `257d0dcbbf3f117908a49534c3a15270e3f4db3c91ef0d5fe1ff7f64eaaf4bd1`
- Evidence manifest (`compliance.json` SHA-256) `ce71e61e47d402b626646da02e8f94b3fde49a80afc67ace81b07311e312c473`
- Reviewer `roles_mvp`, a separate AI reviewer who authored role definitions and did not author the engine or candidates. The manifest omits candidate author identities, so formal independence remains unverified.

## Findings

1. **High · Decision cost.** With 20 reviews among 200 observations, the rule caught 11 of 34 positives and cost 250 synthetic units. Stacking achieved the highest average precision (0.5292) but caught only 10 and cost 260. The neural model caught zero and cost 360. Review the neural failure on development data. Before reconsidering a candidate, freeze costs, prevention assumptions, tie handling and the selection criterion, then estimate paired cost uncertainty on fresh independent data.
2. **High · Label quality.** All assigned pseudo-labels were negative. Each fold missed 24–27 positives despite 91.5–92.4% agreement. The same unknown rows recur across folds. Require per-class coverage and error analysis against independently observed labels before claiming value from self-training.
3. **Medium · Scope.** The audit checks exact target copies only. Biased manual reviews limit fold estimates. One perturbation of a separate clustering fixture cannot demonstrate operational utility. Require leakage and segment checks, repeatability across seeds and recorded author identities before reopening review.

## Checks performed

Inspected `src/specml/engine.py` and `.runs/science-v2/` only. Python checks matched the protocol, engine and all 14 artifact digests, the 13 manifest entries, fold coverage of 334 reviewed rows, separation from 366 unknown rows, prediction lengths, pseudo-label counts and cost arithmetic. The engine fits stacking on out-of-fold scores. All eight budget units were spent. The holdout was already exposed. This review did not access its labels, refit models or independently reproduce average precision.
