# Arquitectura propuesta

## Separación de responsabilidades

- **Spec Kit ML** usa un preset para constitución y plantillas, una extensión para comandos y workflows para procesos compartidos. Evaluar distribución como bundle. Referencias de diseño [Spec Kit](https://github.github.com/spec-kit/index.html), [presets](https://github.com/github/spec-kit/blob/main/docs/presets/overview.md) y [discusión de ML](https://github.com/github/spec-kit/issues/528).
- **Biblioteca de skills** contiene procedimientos verificables e independientes del cliente de IA. Estudiar [RD-Agent](https://github.com/microsoft/RD-Agent) para experimentación y [OpenRSI](https://github.com/FrontisAI/OpenRSI) para evaluación.
- **Motor** controla sesiones, autorizaciones, datos, ejecución y pruebas. Un orquestador de producción como Airflow puede ejecutar ingesta, validación dbt, scoring, llegada de etiquetas, monitoreo y reentrenamiento. La selección de hipótesis y revisión pertenecen al harness.

## Ciclo de vida

```mermaid
flowchart TD
  A[Objetivo y restricciones] --> B[Datos y contratos]
  B --> C[Propuestas y diseño experimental]
  C --> D[Baseline]
  D --> E[Ramas de experimentación]
  E --> F[Evaluación y análisis de errores]
  F -->|Nueva hipótesis| C
  F --> G[Revisión independiente]
  G --> H[Empaquetado y aprobación]
  H --> I[Despliegue y monitoreo]
  I -->|Degradación confirmada| C
  I --> J[Retiro]
```

Cada nodo declara dependencias, entradas, salidas, identidad de ejecución, permisos, límites, política de reintento y gates. Ejecutar ramas independientes dentro de la cuota global. Invalidar descendientes cuando cambien datos, código o protocolo. Reanudar desde evidencia vigente sin repetir efectos externos.

## Contratos y memoria

| Objeto | Campos mínimos | Soporte candidato |
|---|---|---|
| Proyecto | Perfil, restricciones, spec activa, revisión | YAML y Markdown |
| Dataset | Versión, hash, origen, esquema, roles, exposición, split_id | Catálogo local, Parquet, DuckDB, DVC opcional |
| Experimento | ID, padre, hipótesis, cambio, datos, folds, código, entorno, parámetros efectivos, semilla, presupuesto, métricas, artefactos, fallo | MLflow y manifiesto local |
| Dictamen | gate_id, versión, estado, evidencias, hallazgos, severidad, acción, revisor | JSON validado |
| Decisión | Alternativas, justificación, supuestos, consecuencias | Markdown versionado |
| Sesión | Proyecto, fase, dependencias, intentos, consumo, bloqueos, próximo paso | SQLite |
| Promoción | Identidad y hash del candidato, versión registrada, destino, aprobador, vigencia y versión anterior | Registro y bitácora |

En el proyecto consumidor, cada spec puede producir spec.md, business-case.md, data-contract.yaml, data-assessment.md, experiment-design.yaml, evaluation-policy.yaml, risk-assessment.md, plan.md, tasks.md, experiments/, decisions/, checklists/, model-card.md y monitoring-plan.yaml. Versionar referencias a datos privados sin incorporarlos al repositorio.

## Motor experimental

Ejemplo hipotético EXP-007, hijo de EXP-004. Añadir solo variables geográficas sobre dataset v1.2 y split-001. Máximo 20 intentos o 30 minutos. Aceptar si kappa cuadrático aumenta al menos 0,01 sin subir el costo de negocio. Evaluar en validación cruzada, sin acceso al test. Registrar también fallos. Detener ante objetivo alcanzado, presupuesto agotado, falta de mejora según protocolo o bloqueo.

## Interfaz y tecnología

Evaluar Python, uv, Typer, Pydantic, SQLite, Pandera, scikit-learn, Optuna, MLflow, Docker, pytest, Ruff y GitHub Actions. Dependencias de entrenamiento, aceleradores y orquestación por grupos opcionales. Adaptadores de nube según proyecto.

Los comandos propuestos de specml y sus equivalentes /ml.* cubren init, discover, frame, assess, profile, contract, reason, propose, specify, plan, design, baseline, experiment, compare, evaluate, audit, review, package, promote, deploy, monitor, retrain, report, deliver, resume y run. run respeta los mismos controles de cada paso.

L0 recomienda. L1 produce especificaciones y código. L2 ejecuta pruebas locales. L3 itera dentro del presupuesto. L4 opera destinos autorizados con aprobaciones. El motor comprueba permisos y aislamiento antes de ejecutar herramientas.

## Adaptadores de ejecución

El motor conserva decisiones, permisos y presupuesto. El adaptador resuelve datos, prepara tareas y devuelve evidencia. El [adaptador de Databricks](../specs/024-databricks/spec.md) usará Lakeflow Jobs, MLflow y Unity Catalog. Cada tarea tendrá un único orquestador operativo para evitar ejecuciones duplicadas entre Airflow y Databricks.
