# Spec Kit ML · Análisis del proyecto

Revisión del contenido versionado en `c0cacba`. Este informe sintetiza el diseño y señala decisiones pendientes. Las recomendaciones son propuestas de revisión y se mantienen separados los criterios de aceptación originales.

## Qué problema quiere resolver

Spec Kit ML propone un sistema para dirigir y auditar proyectos de aprendizaje automático. Su pregunta inicial es qué decisión puede mejorar alguien con la información disponible en el momento de actuar. De ahí salen la unidad de análisis, el costo de equivocarse, las alternativas y la evidencia necesaria para justificar un cambio. Conservar una regla, conseguir mejores etiquetas o detener el proyecto son conclusiones válidas.

Un ejemplo muestra por qué importa este orden. En el fraude hipotético de la [visión](vision.md), se revisaron 30 000 de dos millones de operaciones, el 1,5 %. Si la regla vigente eligió cuáles revisar, un modelo podría acertar en los casos que esa regla ya encuentra y fallar en el resto. Las operaciones restantes tienen resultado desconocido. Antes de prometer una mejora poblacional hay que entender la selección, definir cuántas alertas se pueden atender y conseguir evidencia independiente. Sin ella, el informe debería acotar sus conclusiones a la población observada.

El valor potencial del sistema está en conservar ese razonamiento durante todo el ciclo. Un revisor debería poder partir de una cifra publicada, localizar el experimento, reconstruir las particiones y entender por qué se autorizó una intervención concreta.

## Qué existe en el repositorio

El [README principal](../README.md) describe la experiencia prevista con `specml`, desde `init` hasta `deliver`. El [README de specs](../specs/README.md) organiza el trabajo por capacidades y propone dos escenarios para una primera entrega. La numeración identifica capacidades y permite desarrollarlas en conjunto.

En el corte revisado hay 35 archivos versionados. Son dos README, la constitución, AGENTS.md, seis documentos de diseño, un YAML ilustrativo y 24 especificaciones. **Las 24 figuran como propuestas.** Las primeras 23 tienen alcance y un criterio inicial por capacidad. La 024 añade un contrato, etapas de prueba y límites. No hay planes ni tareas derivados, paquete instalable, motor, comandos funcionales, definiciones ejecutables de agentes o skills, pruebas automatizadas ni resultados experimentales versionados.

[AGENTS.md](../AGENTS.md) orienta a quien continúa el desarrollo. Pide trabajar en español, conservar identificadores técnicos en inglés, usar rutas relativas y ejemplos sintéticos, separar el proyecto privado de origen y registrar evidencia. Para implementar una entrega pide derivar `plan.md` y `tasks.md` de las specs pertinentes. Propone Python, uv, pytest y Ruff. Las [decisiones](decisions.md) mantienen abiertos el nombre de la CLI, la licencia, las versiones compatibles, los costos por proveedor y el presupuesto de evaluación. La estimación anterior para datos tabulares perdió vigencia al ampliarse el alcance.

## Cómo encajan las arquitecturas

La [arquitectura](architecture.md) permite distinguir cuatro responsabilidades. Esta división ayuda a localizar quién puede tomar una decisión y quién debe hacerla cumplir.

| Responsabilidad | Diseño previsto | Pregunta pendiente |
|---|---|---|
| Especificación | Un preset de GitHub Spec Kit aporta constitución y plantillas, una extensión aporta comandos y los workflows organizan procesos. | ¿Qué versiones permiten regenerar archivos conservando ediciones y resolver la spec activa? |
| Dirección científica | El orquestador selecciona roles, propone hipótesis y encarga procedimientos verificables. Otro responsable revisa el candidato. | ¿Qué contexto mínimo permite cambiar de cliente y demostrar independencia? |
| Ejecución | Una máquina de estados conserva el grafo de trabajo, eventos, cuotas, permisos, reintentos y dictámenes. | ¿Cómo se reconoce una ejecución equivalente y cuándo caduca su evidencia? |
| Operación | Un adaptador materializa tareas en el entorno elegido. Airflow o Lakeflow Jobs podrían programar procesos recurrentes. | ¿Cómo se recupera el identificador de una tarea enviada si se pierde la conexión antes de recibir respuesta? |

La selección de hipótesis permanece en el sistema científico. Para cada tarea operativa se prevé un solo orquestador. Esto evita que dos programadores lancen el mismo entrenamiento. RD-Agent y OpenRSI aparecen como referencias de estudio. La compatibilidad con Spec Kit y los proveedores sigue pendiente de validación.

### Del diagnóstico a la operación

El flujo previsto avanza desde objetivo y restricciones hacia contratos de datos, hipótesis, diseño y baseline. Después abre ramas bajo una cuota común, compara errores y pasa a revisión independiente. Puede volver al diseño si surge otra hipótesis. Para operar un candidato se requieren empaquetado, aprobación, despliegue, seguimiento y eventual retiro. Una degradación confirmada permite reabrir la investigación.

Cada nodo declara entradas, salidas, dependencias, identidad, permisos, límites, reintentos y controles. Si cambia un dato, el código o el protocolo, se invalidan los resultados dependientes. La reanudación debería reutilizar únicamente evidencia vigente. Falta precisar cómo tratar un cambio parcial. Por ejemplo, corregir el formato del informe debería conservar el entrenamiento, mientras que corregir una fuga en las variables obliga a repetir las comparaciones afectadas.

El diseño identifica siete objetos. **Proyecto** conserva perfil y spec activa. **Dataset** registra origen, versión, roles, particiones y exposición. **Experimento** conecta hipótesis, ejecución padre, parámetros efectivos, entorno, consumo y resultados, incluso fallos. **Dictamen** recoge evidencia, revisor y acción. **Decisión** explica alternativas y consecuencias. **Sesión** permite retomar el trabajo. **Promoción** vincula candidato, destino, aprobación y versión recuperable.

Se consideran YAML y Markdown para configuración y decisiones, SQLite para sesiones, Parquet y DuckDB para datos, MLflow y manifiestos para experimentos, y JSON validado para dictámenes. Typer, Pydantic, Pandera, scikit-learn, Optuna, Docker y GitHub Actions son opciones en evaluación. Un punto pendiente es decidir qué registro prevalece si el manifiesto local y el seguimiento remoto discrepan.

### Arquitectura de aprendizaje

La visión separa objetivo, paradigma, modalidad, tarea, familia, entrenamiento, combinación y operación. Una red puede aprender con etiquetas parciales, procesar texto, producir una señal de clasificación y formar parte de un ensamble batch. Cada decisión tiene su propia justificación. El perfil de entrega y el proveedor de ejecución se eligen aparte.

Esta separación permite comparar reglas, estadística, árboles, redes y combinaciones cuando responden a una misma pregunta. Una puntuación de anomalía requiere validación de utilidad antes de interpretarse como fraude. Para combinar señales mediante stacking, el metamodelo debe entrenarse con predicciones obtenidas sobre observaciones excluidas del ajuste de cada modelo base. El costo adicional se compara con el mejor candidato individual.

### Entorno local y Databricks

La [024](../specs/024-databricks/spec.md) depende conceptualmente de ejecución, datos, experimentación, operación y distribución. Propone fijar versiones Delta, resolver permisos en Unity Catalog, traducir el grafo a Lakeflow Jobs mediante Declarative Automation Bundles y enlazar resultados de MLflow con la spec y el código. La promoción identifica nombre completo, versión y destino. El primer uso operativo sería batch. Model Serving queda para después.

La prueba se divide en planificación local sin credenciales, cliente simulado, ejecución acotada en un workspace autorizado y recuperación ante concurrencia o fallo. Cada etapa aporta evidencia distinta. Un plan generado localmente deja abierta la paridad de predicciones en remoto. El núcleo local debe funcionar sin el SDK y respetar la prohibición de ejecutar en nube.

## Constitución, autonomía y revisión

Los ocho principios de la [constitución](../constitution.md) pueden leerse como obligaciones comprobables. Los [controles G0–G8](evaluation.md) ofrecen puntos de verificación. La siguiente relación es una interpretación para orientar pruebas.

| Principio | Evidencia que permitiría comprobarlo | Control relacionado |
|---|---|---|
| Decisión y valor | Actor, intervención, costo del error y proceso vigente | G0 |
| Integridad científica | Contrato, separación de entidades y tiempo, historial de test y transformaciones ajustadas por fold | G1–G4 |
| Comparabilidad | Baseline, particiones comunes cuando proceda, incertidumbre y resultados por segmento | G3–G5 |
| Reproducibilidad | Versiones, semillas, parámetros efectivos, tolerancias y repetición limpia | G4–G6 |
| Gobierno | Permisos, reglas de IA, cuotas externas al agente y autorización de destino | G1, G3, G7 |
| Evidencia | Vínculo entre requisito, tarea, ejecución, artefacto, dictamen y decisión | Todos |
| Operación | Paridad entre interfaces, alertas, responsables, recuperación y retiro | G6–G8 |
| Evolución | Política versionada, análisis de impacto y regresiones repetidas | Transversal, especialmente 021 y 022 |

`GO` requiere evidencia obligatoria. `REVISAR` exige corrección o aclaración. `NO-GO` bloquea dependientes y exige evidencia nueva y reevaluación para cambiar el dictamen. El orquestador carece de autoridad para levantarlo unilateralmente. Falta definir qué controles aplican a cada perfil y cómo registrar una exclusión justificada, por ejemplo cuando una exploración termina antes de producción.

La autonomía prevista crece desde recomendar (L0), generar especificaciones y código (L1), probar localmente (L2) e iterar bajo presupuesto (L3) hasta operar destinos autorizados con aprobación (L4). El [YAML de ejemplo](../examples/project.yaml) usa permisos por acción. Permite explorar y experimentar, exige aprobación para instalar, desplegar y publicar, y desactiva la nube. Fija 30 experimentos y 180 minutos para `ordinal-housing-demo`. Falta definir la intersección entre nivel, acción, perfil y política. Una prueba útil sería intentar ejecutar en remoto con L4 y `cloud_execution: false` y comprobar el bloqueo antes de enviar la tarea.

## Agentes, skills y perfiles

El [catálogo](catalog.md) enumera 38 roles y 47 skills en seis áreas. Un rol asigna responsabilidad, una skill describe cómo realizar y comprobar un procedimiento y un perfil fija prioridades y entregables. Varios roles compatibles pueden compartir ejecutor. La independencia de la revisión requiere identificar al autor y al revisor aunque cambie el cliente.

| Área | Roles / skills | Ejemplo de colaboración prevista |
|---|---|---|
| Dirección | 6 / 6 | `problem-framer` aclara la intervención y `experiment-designer` fija la comparación. |
| Datos | 6 / 7 | `labeling-strategist` investiga la selección y `data-quality` comprueba duplicados. |
| Modelado | 9 / 10 | Especialistas comparan ramas y `ensemble-engineer` analiza errores complementarios. |
| Revisión | 7 / 11 | `leakage-auditor` busca fugas y `business-evaluator` estima el impacto. |
| Operación | 5 / 8 | `mlops-engineer` verifica la versión servida y `monitoring-engineer` sigue señales de degradación. |
| Entrega | 5 / 5 | `technical-writer` prepara el informe y `delivery-reviewer` contrasta cifras con artefactos. |

Cada futura definición en `skills/<nombre>/SKILL.md` debe indicar activación, límites, entradas, procedimiento, permisos, salidas y aceptación. El catálogo ilustra un dictamen G2 que detecta el precio en texto libre. La salida incluye la evidencia y la acción correctiva. Para automatizarlo faltan esquemas que permitan rechazar una salida incompleta antes de que otra tarea la consuma.

Se propone generar adaptadores para Claude Code, Codex y Kiro desde una fuente común. La prueba decisiva sería cambiar de cliente y recuperar spec activa, protocolo, presupuesto restante, hallazgos y siguiente tarea sin depender del chat anterior.

Los diez perfiles son `technical-assessment`, `research`, `exploratory`, `proof-of-concept`, `production`, `competition`, `consulting`, `existing-project`, `audit` y `educational`. El [perfil de prueba técnica](technical-assessment.md) tiene mayor desarrollo. Reserva tiempo de entrega, prioriza obligaciones antes de extras, exige ejecución limpia y prepara la sustentación. Sus lecciones se traducen en regresiones concretas. Dividir un test observado conserva su exposición. Sustituir un candidato aprobado obliga a obtener otra autorización. Cambiar de spec debe actualizar las referencias de todos los clientes.

## Lectura de las 24 especificaciones

La columna central resume el criterio inicial. La última propone cómo concretarlo antes de desarrollar cada capacidad.

| Spec | Qué debe demostrar | Qué falta definir o probar |
|---|---|---|
| [001 Fundamentos](../specs/001-foundations/spec.md) | Diagnosticar dos reglas incompatibles. | Orden de precedencia y restricciones que ningún perfil puede relajar. |
| [002 Descubrimiento](../specs/002-problem-discovery/spec.md) | Comparar costos, alternativas y sesgo con etiquetas parciales. | Cuándo suspender el entrenamiento por falta de evidencia. |
| [003 Taxonomía](../specs/003-ml-taxonomy/spec.md) | Representar composiciones y explicar rutas inviables. | Distinguir ausencia de etiquetas para ajuste y para evaluación. |
| [004 Spec Kit](../specs/004-spec-kit-integration/spec.md) | Reinicializar conservando cambios y cambiar de spec. | Versiones compatibles y propiedad de archivos generados. |
| [005 Agentes](../specs/005-agent-framework/spec.md) | Retomar en otro cliente separando autor y revisor. | Identidad, permisos y contenido del traspaso. |
| [006 Skills](../specs/006-skills-framework/spec.md) | Bloquear salidas incompletas. | Esquemas versionados y errores de validación. |
| [007 Motor](../specs/007-runtime/spec.md) | Reanudar ramas pendientes sin duplicar efectos. | Prueba de interrupción entre ejecución y persistencia. |
| [008 Datos](../specs/008-data-intelligence/spec.md) | Encontrar duplicados y proxies preservando originales. | Caso limpio de control para medir falsas alarmas. |
| [009 Diseño](../specs/009-experimental-design/spec.md) | Rechazar cortes temporales inválidos y heredar exposición. | Linaje de particiones y registro de accesos. |
| [010 Supervisado](../specs/010-supervised-learning/spec.md) | Compartir folds y medir distancia ordinal. | Criterios propios de regresión y ranking. |
| [011 No supervisado](../specs/011-unsupervised-learning/spec.md) | Medir estabilidad, utilidad y sensibilidad sin etiquetas. | Evidencia específica para anomalías y reducción de dimensión. |
| [012 Semi y autosupervisado](../specs/012-semi-self-supervised/spec.md) | Conservar origen de etiquetas y aislar test. | Separar pruebas de pseudoetiquetado, aprendizaje activo y preentrenamiento. |
| [013 Deep learning](../specs/013-deep-learning/spec.md) | Ofrecer alternativa sin GPU o explicar bloqueo. | Comparar transferencia y ajuste desde cero bajo presupuesto. |
| [014 Especializadas](../specs/014-specialized-learning/spec.md) | Probar series, grafos, recomendación, optimización y refuerzo con protocolos propios. | Registrar cobertura independiente por adaptador. |
| [015 Ensambles](../specs/015-ensemble-hybrid/spec.md) | Proteger stacking y comparar costo individual. | Rastrear el fold que produjo cada predicción. |
| [016 Experimentos](../specs/016-experiment-engine/spec.md) | Reutilizar evidencia vigente y detener intentos sin cuota. | Identidad de experimento y reserva simultánea de recursos. |
| [017 Evaluación](../specs/017-evaluation/spec.md) | Bloquear cifras sin respaldo y regresiones críticas. | Umbrales por segmento acordados antes de comparar. |
| [018 Operación](../specs/018-mlops/spec.md) | Preservar versión aprobada y restaurar la anterior. | Comprobar la versión realmente servida tras el fallo. |
| [019 Perfiles](../specs/019-project-profiles/spec.md) | Cambiar obligaciones sobre los mismos datos. | Matriz de permisos y entregables por perfil. |
| [020 Entrega](../specs/020-delivery/spec.md) | Vincular cada requisito y cifra con evidencia. | Detectar informes obsoletos al invalidar una ejecución. |
| [021 Evaluación del sistema](../specs/021-harness-evaluation/spec.md) | Medir detección, falsos positivos, recuperación, costo y trazabilidad por cliente. | Casos de control, repeticiones y tolerancias. |
| [022 Mejora continua](../specs/022-continuous-improvement/spec.md) | Revisar cambios de política tras pruebas de regresión. | Autoridad de aprobación y reversión de cambios. |
| [023 Distribución](../specs/023-distribution/spec.md) | Inicializar y ejecutar en limpio sin GPU. | Matriz de instalación mínima y dependencias opcionales. |
| [024 Databricks](../specs/024-databricks/spec.md) | Planificar, simular, ejecutar con autorización y recuperar versiones. | Evidencia separada por etapa y tolerancia local/remota. |

## Prioridades que se desprenden del análisis

**1. Probar primero la cadena de evidencia.** La primera entrega del índice involucra 15 specs contando las referencias del texto. El riesgo es interpretar cada referencia como obligación de implementar toda la capacidad. Conviene delimitar un recorrido local pequeño con una decisión, un contrato de datos, una partición, un presupuesto y un dictamen persistido. Incluir explícitamente la parte de 020 que genera la matriz de cumplimiento ya solicitada. La ruta por bloques también debería ubicar 024 como extensión opcional.

**2. Ejecutar los dos escenarios de la hoja de ruta.** En fraude sintético, comparar regla, supervisado, anomalías y semisupervisado con presupuesto compartido. Evaluar stacking fuera de fold y razonar si se justifica deep learning. Inyectar una fuga, observar el bloqueo, corregirla y exigir nueva evidencia. Interrumpir dos ramas y comprobar que se reanuda solo lo pendiente. En segmentación sin etiquetas, comprobar que se puede avanzar sin variable objetivo y que se informa estabilidad, sensibilidad y utilidad. Así se pone a prueba la flexibilidad del diseño desde la primera entrega.

**3. Separar la calidad del modelo de la calidad del sistema.** La 017 juzga candidatos. La 021 juzga si el proceso detecta errores, respeta límites y se recupera. El documento de evaluación propone doce casos sintéticos, desde precios ordinales hasta control simulado. Conviene combinar casos limpios y alterados, registrar semillas, consumo, intervenciones y tiempos, y repetir bajo las mismas condiciones por cliente. Un modelo con buen rendimiento seguiría siendo inadmisible si hubo fuga o faltan artefactos.

**4. Delimitar qué se puede declarar verificado.** Una ejecución local de fraude cubriría partes de varias specs. Quedarían abiertas, entre otras, la evaluación ordinal de 010, el preentrenamiento de 012, la portabilidad entre clientes y la ejecución remota. La evidencia debería identificar escenario, modalidad, adaptador, versión y resultado. Esta distinción permite ampliar el alcance sin confundir una demostración puntual con cobertura general.

## Alcance de esta revisión

Se revisaron el historial reciente y el inventario mediante `git status -sb`, `git log -3 --oneline` y `git ls-files`. Se leyó el contenido de los archivos versionados con `cat`. El análisis se limita al repositorio en el corte indicado. No se ejecutaron experimentos, servicios externos ni pruebas de compatibilidad. Los ejemplos y criterios describen resultados esperados.
