# Agent and skill catalog

[Problem discovery](../specs/002-problem-discovery/spec.md) implements the problem-framer and initial solution-architect responsibilities through ml-business-understanding. Its four installed skills are listed in the spec. See [roles.json](../agents/roles.json) for all sixteen local roles. The broader catalog below is proposed.

## Agents and handoffs between phases

The 38 roles below represent proposed capabilities. The orchestrator activates only those needed. A skill is a reusable procedure. For example, the experiment designer selects a splitting strategy, the researcher applies it and the auditor checks compliance.

### Direction and reasoning

| Agent | Responsibility and deliverable |
|---|---|
| ml-orchestrator | Resolve the active spec, assign tasks and maintain the graph and its blockers |
| problem-framer | Translate the need into a measurable decision with an owner |
| solution-architect | Compare alternatives and deliver a prioritized portfolio |
| research-agent | Investigate methods and record sources, limits and applicability |
| experiment-designer | Set hypotheses, splits, metrics and stopping rules |
| resource-planner | Estimate compute, cost and time. Reserve time for delivery |

### Data

| Agent | Responsibility and deliverable |
|---|---|
| data-discovery | Inventory sources, permissions and availability over time |
| data-understanding | Characterize distributions, dependencies and representativeness |
| data-quality | Check contracts, duplicates and consistency |
| data-engineer | Produce versioned, reproducible transformations |
| feature-engineer | Build representations and demonstrate their availability at inference |
| labeling-strategist | Assess label selection and quality. Propose further reviews |

### Modeling specialists

| Agent | Responsibility and deliverable |
|---|---|
| supervised-learning | Compare classification, regression or ranking against simple baselines |
| unsupervised-learning | Evaluate cluster stability, anomalies and representations |
| semi-supervised-learning | Control pseudo-labeling, propagation and validation on real labels |
| deep-learning | Evaluate neural networks, self-supervised pretraining, transfer and resource needs |
| time-series | Define horizons and run temporal backtests |
| statistical-modeling | Estimate probabilistic baselines, assumptions and uncertainty |
| ensemble-engineer | Measure complementarity and test combinations without leakage |
| optimization-specialist | Translate predictions into decisions under feasibility constraints |
| reinforcement-learning | Evaluate sequential policies in separate episodes and authorized environments |

### Review

| Agent | Responsibility and deliverable |
|---|---|
| model-evaluator | Compare metrics, stability and uncertainty |
| business-evaluator | Estimate costs, benefits and sensitivity to assumptions |
| scientific-reviewer | Independently review design, evidence and conclusions |
| leakage-auditor | Audit splits, test exposure and target proxies |
| explainability-reviewer | Check global and segment-level interpretations |
| responsible-ai-reviewer | Document privacy risks, bias and impact |
| code-reviewer | Review tests, maintainability and reproducibility in a clean environment |

### Engineering and operations

| Agent | Responsibility and deliverable |
|---|---|
| ml-engineer | Package the model and demonstrate parity across interfaces |
| mlops-engineer | Register, deploy and rehearse restoring the previous version |
| monitoring-engineer | Define signals, alerts and owners |
| retraining-manager | Investigate degradation and initiate comparison with the current model |
| infrastructure-engineer | Prepare reproducible environments and set access and resource limits |

### Communication and delivery

| Agent | Responsibility and deliverable |
|---|---|
| technical-writer | Write documentation and cards with traceable evidence |
| notebook-author | Build a narrative that runs end to end |
| visualization-specialist | Design charts with units, population and uncertainty |
| presentation-builder | Organize decisions, results and limitations for the audience |
| delivery-reviewer | Check requirements, permitted files and readiness to defend the work |

### Handoffs

Each agent receives an objective, versioned inputs, permitted resources and a completion criterion. It returns GO, REVIEW or NO-GO along with findings, assumptions, artifacts, risks and the next action. For example, if the auditor finds prices in free text, the orchestrator blocks the text branch, returns the finding to the feature engineer and requires a new audit before rebuilding the ensemble.

## Skills by area

The orchestrator selects roles as needed. One executor may take on multiple compatible roles. Keep independent review separate from candidate authorship. Maintain a single source definition and test parity across Claude Code, Codex and Kiro.

| Area | Roles | Initial skills |
|---|---|---|
| Direction | ml-orchestrator, problem-framer, solution-architect, research-agent, experiment-designer, resource-planner | problem-framing, business-kpi, cost-matrix, ml-feasibility, experiment-design, sample-size-review |
| Data | data-discovery, data-understanding, data-quality, data-engineer, feature-engineer, labeling-strategist | data-profiling, data-contract, dataset-versioning, duplicate-detection, target-audit, point-in-time-validation, feature-selection |
| Modeling | supervised-learning, unsupervised-learning, semi-supervised-learning, deep-learning, time-series, statistical-modeling, ensemble-engineer, optimization-specialist, reinforcement-learning | split-strategy, cross-validation, baseline, model-tournament, hyperparameter-tuning, clustering, pseudo-labeling, self-supervision, transfer-learning, stacking |
| Review | model-evaluator, business-evaluator, scientific-reviewer, leakage-auditor, explainability-reviewer, responsible-ai-reviewer, code-reviewer | leakage-audit, metric-selection, calibration, threshold-optimization, error-analysis, bootstrap-ci, significance-testing, stability-analysis, shap-analysis, segment-analysis, fairness-audit |
| Operations | ml-engineer, mlops-engineer, monitoring-engineer, retraining-manager, infrastructure-engineer | model-packaging, inference-parity, batch-inference, api-inference, drift-detection, performance-monitoring, retraining, rollback |
| Delivery | technical-writer, notebook-author, visualization-specialist, presentation-builder, delivery-reviewer | model-card, dataset-card, experiment-report, executive-summary, defense-preparation |

## Skill contract

Each `skills/<name>/SKILL.md` describes activation, limits, inputs, procedure, permissions, outputs and acceptance. Include `scripts/`, `references/`, `schemas/` and `tests/` as appropriate. The example below shows `leakage-audit` output for a synthetic pricing dataset.

```json
{
  "gate_id": "G2",
  "version": 1,
  "status": "NO-GO",
  "evidence": ["audit/target-proxy.json"],
  "findings": [{"column": "description", "reason": "explicit price"}],
  "severity": "critical",
  "action": "sanitize the text and repeat the audit",
  "reviewer": "leakage-auditor"
}
```

## Profiles

| Profile | Priority |
|---|---|
| technical-assessment | Brief, deadline, reproducibility and oral defense |
| research | Literature, hypotheses, uncertainty and negative evidence |
| exploratory | Initial assessment and follow-up questions |
| proof-of-concept | Feasibility within budget |
| production | Reliability, permissions, operations and rollback |
| competition | Participation rules, validation and submission format |
| consulting | Decision, impact and handover to the client |
| existing-project | Inventory, compatibility and incremental migration |
| audit | Independent review and reproducible findings |
| educational | Explanation, exercises and assessment of learning |
