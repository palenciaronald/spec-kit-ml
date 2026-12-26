# Catálogo propuesto

## Agentes y entregas entre fases

Los 38 roles siguientes son capacidades propuestas. El orquestador activa solo las necesarias. Una skill es un procedimiento reutilizable. Por ejemplo, el diseñador experimental elige la estrategia de partición, el investigador la utiliza y el auditor verifica que se respetó.

### Dirección y razonamiento

| Agente | Responsabilidad y entrega |
|---|---|
| ml-orchestrator | Resolver spec activa, asignar tareas y mantener el grafo y sus bloqueos |
| problem-framer | Traducir la necesidad en una decisión medible con un responsable |
| solution-architect | Comparar alternativas y entregar el portafolio priorizado |
| research-agent | Investigar métodos y registrar fuentes, límites y aplicabilidad |
| experiment-designer | Fijar hipótesis, particiones, métricas y reglas de parada |
| resource-planner | Estimar cómputo, costo y tiempo. Reservar margen para la entrega |

### Datos

| Agente | Responsabilidad y entrega |
|---|---|
| data-discovery | Inventariar fuentes, permisos y disponibilidad temporal |
| data-understanding | Caracterizar distribución, dependencia y representatividad |
| data-quality | Validar contratos, duplicados y consistencia |
| data-engineer | Producir transformaciones versionadas y reproducibles |
| feature-engineer | Construir representaciones y demostrar su disponibilidad al inferir |
| labeling-strategist | Evaluar selección y calidad de etiquetas. Proponer nuevas revisiones |

### Especialistas en modelado

| Agente | Responsabilidad y entrega |
|---|---|
| supervised-learning | Comparar clasificación, regresión o ranking con referencias simples |
| unsupervised-learning | Evaluar estabilidad de grupos, anomalías y representaciones |
| semi-supervised-learning | Controlar pseudoetiquetas, propagación y validación con etiquetas reales |
| deep-learning | Evaluar redes, preentrenamiento autosupervisado, transferencia y recursos |
| time-series | Definir horizontes y producir evaluación retrospectiva temporal |
| statistical-modeling | Estimar referencias probabilísticas, supuestos e incertidumbre |
| ensemble-engineer | Medir complementariedad y probar combinaciones sin contaminación |
| optimization-specialist | Traducir predicciones en decisiones bajo restricciones de factibilidad |
| reinforcement-learning | Evaluar políticas secuenciales en episodios separados y entornos autorizados |

### Revisión

| Agente | Responsabilidad y entrega |
|---|---|
| model-evaluator | Comparar métricas, estabilidad e incertidumbre |
| business-evaluator | Estimar costos, beneficios y sensibilidad a supuestos |
| scientific-reviewer | Revisar independientemente diseño, evidencia y conclusiones |
| leakage-auditor | Auditar particiones, exposición del test y proxies del objetivo |
| explainability-reviewer | Verificar interpretaciones globales y por segmento |
| responsible-ai-reviewer | Documentar riesgos de privacidad, sesgo e impacto |
| code-reviewer | Revisar pruebas, mantenibilidad y reproducción en entorno limpio |

### Ingeniería y operación

| Agente | Responsabilidad y entrega |
|---|---|
| ml-engineer | Empaquetar y demostrar paridad entre interfaces |
| mlops-engineer | Registrar, desplegar y ensayar recuperación de la versión anterior |
| monitoring-engineer | Definir señales, alertas y responsables |
| retraining-manager | Investigar degradación e iniciar comparación con el modelo vigente |
| infrastructure-engineer | Preparar entornos reproducibles y límites de acceso y consumo |

### Comunicación y entrega

| Agente | Responsabilidad y entrega |
|---|---|
| technical-writer | Redactar documentación y fichas con evidencia rastreable |
| notebook-author | Construir una narrativa ejecutable de principio a fin |
| visualization-specialist | Diseñar gráficos con unidades, población e incertidumbre |
| presentation-builder | Organizar decisiones, resultados y limitaciones para la audiencia |
| delivery-reviewer | Comprobar requisitos, archivos permitidos y preparación de la defensa |

### Traspaso de trabajo

Cada agente recibe objetivo, entradas versionadas, recursos permitidos y criterio de cierre. Devuelve estado GO, REVISAR o NO-GO, hallazgos, supuestos, artefactos, riesgos y siguiente acción. Por ejemplo, si el auditor detecta precios en texto libre, el orquestador bloquea la rama textual, devuelve el hallazgo al ingeniero de variables y exige una nueva auditoría antes de reconstruir el ensamble.

## Mapa de skills por área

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
