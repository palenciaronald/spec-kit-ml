# Catálogo propuesto

El orquestador selecciona roles por necesidad. Un mismo ejecutor puede asumir varios roles compatibles. Separar la revisión independiente de la autoría del candidato. Mantener una definición fuente y probar paridad entre Claude Code, Codex y Kiro.

| Área | Roles | Skills iniciales |
|---|---|---|
| Dirección | ml-orchestrator, problem-framer, solution-architect, research-agent, experiment-designer, resource-planner | problem-framing, business-kpi, cost-matrix, ml-feasibility, experiment-design, sample-size-review |
| Datos | data-discovery, data-understanding, data-quality, data-engineer, feature-engineer, labeling-strategist | data-profiling, data-contract, dataset-versioning, duplicate-detection, target-audit, point-in-time-validation, feature-selection |
| Modelado | supervised-learning, unsupervised-learning, semi-supervised-learning, deep-learning, time-series, statistical-modeling, ensemble-engineer, optimization-specialist, reinforcement-learning | split-strategy, cross-validation, baseline, model-tournament, hyperparameter-tuning, clustering, pseudo-labeling, self-supervision, transfer-learning, stacking |
| Revisión | model-evaluator, business-evaluator, scientific-reviewer, leakage-auditor, explainability-reviewer, responsible-ai-reviewer, code-reviewer | leakage-audit, metric-selection, calibration, threshold-optimization, error-analysis, bootstrap-ci, significance-testing, stability-analysis, shap-analysis, segment-analysis, fairness-audit |
| Operación | ml-engineer, mlops-engineer, monitoring-engineer, retraining-manager, infrastructure-engineer | model-packaging, inference-parity, batch-inference, api-inference, drift-detection, performance-monitoring, retraining, rollback |
| Entrega | technical-writer, notebook-author, visualization-specialist, presentation-builder, delivery-reviewer | model-card, dataset-card, experiment-report, executive-summary, defense-preparation |

## Contrato de skill

Cada skills/<nombre>/SKILL.md describe activación, límites, entradas, procedimiento, permisos, salidas y aceptación. Adjuntar scripts/, references/, schemas/ y tests/ según corresponda. Ejemplo de salida de leakage-audit para un conjunto sintético de precios.

```json
{
  "gate_id": "G2",
  "version": 1,
  "status": "NO-GO",
  "evidence": ["audit/target-proxy.json"],
  "findings": [{"column": "description", "reason": "precio explícito"}],
  "severity": "critical",
  "action": "sanitizar texto y repetir auditoría",
  "reviewer": "leakage-auditor"
}
```

## Perfiles

| Perfil | Prioridad |
|---|---|
| technical-assessment | Enunciado, plazo, reproducibilidad y sustentación |
| research | Literatura, hipótesis, incertidumbre y evidencia negativa |
| exploratory | Diagnóstico y siguientes preguntas |
| proof-of-concept | Viabilidad bajo presupuesto |
| production | Fiabilidad, permisos, operación y rollback |
| competition | Reglas de participación, validación y formato de entrega |
| consulting | Decisión, impacto y transferencia al cliente |
| existing-project | Inventario, compatibilidad y migración incremental |
| audit | Revisión independiente y hallazgos reproducibles |
| educational | Explicación, ejercicios y evaluación del aprendizaje |
