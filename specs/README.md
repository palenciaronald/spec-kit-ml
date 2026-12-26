# Hoja de ruta

Cada documento describe alcance y aceptación inicial. El número identifica una capacidad, no una dependencia obligatoria. Estados previstos: propuesta, diseñada, implementada, verificada. Registrar la evidencia por separado para cada adaptador y modalidad.

## Primera entrega transversal propuesta

Combinar 001–003, 007–009, 011–012, 015, 017, 019 y 021 en un caso sintético de fraude con etiquetas parciales. Producir un diagnóstico, una regla baseline, una rama supervisada (010), una de anomalías y una semisupervisada. Evaluar combinación fuera de fold y justificar si procede emplear deep learning (013). Aplicar un presupuesto común (016). Exigir que el proceso se reanude tras interrupción, bloquee una fuga inyectada y produzca una matriz de cumplimiento. Repetir en segmentación sin etiquetas para comprobar que el flujo no exige una variable objetivo.

## Rutas de desarrollo

- Fundamentos y clientes: 001 a 007.
- Datos, experimentos y evaluación: 008 a 017.
- Operación, perfiles y entrega: 018 a 020.
- Evaluación, mejora continua y distribución: 021 a 023. Crear los casos de regresión junto a cada capacidad.

## Especificaciones

- [001 · Fundamentos](001-foundations/spec.md) — Definir precedencia entre constitución, políticas, perfil y configuración.
- [002 · Descubrimiento](002-problem-discovery/spec.md) — Generar ficha de decisión, preguntas y portafolio priorizado.
- [003 · Taxonomía](003-ml-taxonomy/spec.md) — Representar modalidad, tarea, paradigma, familia y combinación por separado.
- [004 · Integración con Spec Kit](004-spec-kit-integration/spec.md) — Crear preset, extensión, plantillas y workflows versionados.
- [005 · Agentes](005-agent-framework/spec.md) — Declarar responsabilidades, permisos, delegación y traspaso de contexto.
- [006 · Skills](006-skills-framework/spec.md) — Descubrir habilidades por contrato y validar entradas y salidas.
- [007 · Motor de ejecución](007-runtime/spec.md) — Persistir grafo, eventos, permisos, cuotas y reintentos.
- [008 · Datos](008-data-intelligence/spec.md) — Versionar fuentes y ejecutar EDA, contratos y auditoría de leakage.
- [009 · Diseño experimental](009-experimental-design/spec.md) — Fijar hipótesis, folds, métricas, presupuesto y parada.
- [010 · Supervisado](010-supervised-learning/spec.md) — Comparar baselines y candidatos de clasificación, regresión y ranking.
- [011 · No supervisado](011-unsupervised-learning/spec.md) — Cubrir clustering, anomalías y reducción de dimensión.
- [012 · Semi y autosupervisado](012-semi-self-supervised/spec.md) — Gestionar pseudoetiquetas, aprendizaje activo y preentrenamiento.
- [013 · Deep learning](013-deep-learning/spec.md) — Evaluar redes desde cero y transferencia según modalidad y recursos.
- [014 · Tareas especializadas](014-specialized-learning/spec.md) — Diseñar adaptadores para series, grafos, recomendación, optimización y refuerzo.
- [015 · Ensambles e híbridos](015-ensemble-hybrid/spec.md) — Combinar señales y analizar complementariedad de errores.
- [016 · Experimentación](016-experiment-engine/spec.md) — Registrar hipótesis, parentesco, búsqueda, fallos y consumo.
- [017 · Evaluación](017-evaluation/spec.md) — Comparar evidencia técnica, estadística, económica y por segmentos.
- [018 · Operación](018-mlops/spec.md) — Empaquetar, desplegar, monitorear, reentrenar y retirar versiones.
- [019 · Perfiles](019-project-profiles/spec.md) — Separar prioridades, permisos y entregables del método científico.
- [020 · Entrega](020-delivery/spec.md) — Generar notebooks, ficha de modelo, informe, arquitectura y sustentación según perfil.
- [021 · Evaluación del harness](021-harness-evaluation/spec.md) — Construir benchmarks sintéticos y fallos inyectados.
- [022 · Mejora continua](022-continuous-improvement/spec.md) — Convertir retrospectivas en propuestas versionadas y aisladas.
- [023 · Distribución](023-distribution/spec.md) — Empaquetar CLI, adaptadores, ejemplos y grupos opcionales.
- [024 · Databricks](024-databricks/spec.md) — Ejecutar y gobernar proyectos en Databricks mediante un adaptador opcional.
