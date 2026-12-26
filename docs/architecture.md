# Arquitectura propuesta

## Arquitectura completa del harness

El ciclo de experimentación conecta la decisión de negocio con la evidencia. El arquitecto propone rutas. El motor determina cuáles son ejecutables, conserva el historial de cada intento y devuelve los resultados al diseñador experimental. Un proyecto puede terminar con un modelo, una regla, una solicitud de mejores datos o una decisión fundamentada de detenerse.

```mermaid
flowchart TB
    U[Usuario y responsable de la decisión] --> A
    subgraph A[1. Interacción y especificación]
      A1[Spec Kit] --> A2[Perfil, requisitos y restricciones]
      A2 --> A3[Criterios de aceptación]
    end
    A --> B
    subgraph B[2. Razonamiento y diseño]
      B1[Descubrimiento del problema] --> B2[Diagnóstico de datos]
      B2 --> B3[Alternativas e hipótesis]
    end
    B --> C
    subgraph C[3. Orquestación]
      C1[Selección de agentes y skills] --> C2[Grafo de tareas]
      C3[Estado, permisos y presupuesto] --> C2
    end
    C --> D
    subgraph D[4. Capacidades ML combinables]
      D1[Supervisado y no supervisado]
      D2[Semi y autosupervisado]
      D3[Redes, transferencia y refuerzo]
      D4[Estadística, optimización y ensambles]
    end
    D --> E
    subgraph E[5. Ciclo experimental]
      E1[Protocolo y baseline] --> E2[Ejecución y registro]
      E2 --> E3[Comparación y análisis de errores]
      E3 -->|Nueva hipótesis compatible| E1
    end
    E --> F
    subgraph F[6. Validación y gobierno]
      F1[Revisión científica y de negocio] --> F2[Controles y aprobación]
    end
    F -->|Cambia la pregunta| B
    F -->|Candidato aprobado| G
    subgraph G[7. Ciclo operativo]
      G1[Empaquetado y despliegue] --> G2[Monitoreo y recuperación]
      G2 --> G3[Retiro]
    end
    G2 -->|Investigar degradación| B
```

### Qué se conserva al cruzar cada capa

| Transición | Evidencia entregada | Qué puede impedir avanzar |
|---|---|---|
| Especificación → diseño | Decisión, plazo, obligaciones y permisos | Se desconoce quién actuará o cuándo |
| Diseño → orquestación | [Diagnóstico y alternativas](vision.md), hipótesis y condiciones | Datos incompatibles con la decisión |
| Orquestación → capacidades | [Grafo versionado](workflows.md), contratos, cuotas y [roles](catalog.md) | Dependencia ausente, acceso denegado o presupuesto insuficiente |
| Capacidades → experimentación | Candidatos, transformaciones y protocolo reproducible | Acceso indebido a etiquetas o folds incompatibles |
| Experimentación → revisión | [Resultados, descartes e incertidumbre](experimentation.md) | Resultados incomparables o ausencia de evidencia |
| Revisión → operación | Versión, aprobación, destino y recuperación | La versión aprobada cambió |
| Operación → diseño | Lotes, alertas, etiquetas tardías y cambios de contexto | Una alerta sin diagnóstico requiere investigación |

### Una solución vista desde tres decisiones independientes

1. **Cómo abordar el problema.** Descubrir si conviene predecir, segmentar, aprender representaciones, optimizar una acción o conseguir más información.
2. **Cómo ejecutarlo.** Seleccionar agentes, skills y un entorno local o remoto. El adaptador traduce las tareas al entorno y devuelve evidencia comparable.
3. **Para quién se entrega.** El perfil de prueba técnica prioriza el enunciado y la sustentación. Investigación exige más detalle experimental. Producción añade operación, recuperación y responsables.

Ejemplo: una investigación local puede descubrir que un modelo ordinal basta. Una prueba técnica reutiliza el protocolo para generar un notebook y explicar la elección. Un despliegue en Databricks añade verificación de paridad, permisos y monitoreo. Cambiar de perfil obliga a revisar los requisitos afectados antes de reutilizar evidencia.

### Controles transversales

```mermaid
flowchart LR
    S[Constitución y spec activa] --> O[Orquestador]
    O --> A[Agentes y skills]
    A --> X[Ejecución aislada]
    X --> R[Artefactos y métricas]
    R --> Q[Validaciones independientes]
    Q -->|GO| P[Siguiente fase]
    Q -->|REVISAR| O
    Q -->|NO-GO| H[Bloqueo y revisión humana]
    O <--> M[Memoria de proyecto y ejecución]
    R --> M
    M --> Q
```

Las restricciones se aplican en el punto de ejecución. Por ejemplo, el investigador recibe una vista de desarrollo y el evaluador final obtiene acceso limitado al conjunto reservado. El registro de exposición sobrevive a cambios de sesión y subdivisiones del dataset.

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
