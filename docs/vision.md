# De un problema abierto a alternativas evaluables

## Distinción fundamental para el diseño

«Supervisado», «deep learning» y «ensamble» responden preguntas distintas. El primero describe qué señal guía el aprendizaje, el segundo identifica una familia de técnicas y el tercero explica cómo se combinan predicciones. Un encoder puede aprender de texto sin etiquetas, afinarse con ejemplos etiquetados y aportar una señal a un ensamble con boosting.

El primer rol activo es el arquitecto de soluciones junto al responsable de formular el problema. Su entrega incluye una recomendación, alternativas, supuestos verificables y la evidencia que podría cambiar la elección. El usuario puede corregir la interpretación antes de consumir recursos de entrenamiento.

```mermaid
flowchart TD
    A[Problema abierto] --> B[Decisión, actor e instante de acción]
    B --> C[Inventario de fuentes y etiquetas]
    C --> D[Restricciones, presupuesto y recursos]
    D --> E{¿Hay base para experimentar?}
    E -->|Falta evidencia| F[Solicitar datos o aclaraciones]
    F --> C
    E -->|Sí| G[Comparar rutas viables]
    G --> H[Reglas, estadística y optimización]
    G --> I[Supervisado]
    G --> J[No supervisado]
    G --> K[Semi y autosupervisado]
    H --> L[Diseñar candidatos individuales e híbridos]
    I --> L
    J --> L
    K --> L
    L --> M[Evaluar redes, transferencia y otras familias]
    M --> N[Portafolio priorizado y criterios de descarte]
    N --> O[Plan experimental o cierre justificado]
```

### Preguntas que cambian la ruta

| Observación inicial | Decisión que orienta | Comprobación previa |
|---|---|---|
| Hay etiquetas abundantes | Establecer referencia supervisada | Disponibilidad al predecir, representatividad y retraso |
| Solo una fracción tiene etiqueta | Comparar supervisado, pseudoetiquetado y aprendizaje activo | Sesgo de revisión y validación en etiquetas reales |
| Se buscan grupos sin etiquetas | Evaluar segmentación o representaciones | Estabilidad y acción diferente por grupo |
| La pregunta es qué intervención funciona | Examinar diseño causal o experimento controlado | Tratamiento, resultado y comparabilidad |
| Hay imágenes, audio o texto | Evaluar transferencia frente a referencias simples | Derechos de uso, señal, memoria y latencia |
| Las acciones afectan observaciones futuras | Considerar políticas secuenciales y simulación | Entorno evaluable y límites de acción |
| Una regla ya cumple el objetivo | Estimar valor incremental de experimentar | Costo total y riesgo de cambiarla |

## Fase cero

1. Identificar quién actúa, en qué momento, con qué información y qué resultado espera cambiar. Distinguir predicción, intervención causal, descripción y optimización.
2. Inventariar fuentes, modalidades, unidades independientes, cobertura temporal, representatividad, faltantes, duplicados, etiquetas y mecanismo de selección. Registrar incógnitas y qué decisiones dependen de resolverlas.
3. Medir disponibilidad de CPU, GPU, memoria, tiempo, presupuesto, latencia, explicabilidad, privacidad y permisos. Estimar si obtener mejores etiquetas aporta más que entrenar otro modelo.
4. Proponer alternativas incluyendo el proceso vigente y métodos estadísticos. Para cada ruta registrar requisitos, evidencia a favor, riesgos, costo, criterio de descarte y siguiente experimento barato.
5. Construir un grafo de hipótesis. Priorizar por valor de información, viabilidad y costo. Pedir aclaración cuando una decisión material carezca de soporte. Devolver una recomendación con alternativas descartadas y razones verificables.

## Dimensiones combinables

| Eje | Opciones |
|---|---|
| Objetivo | Describir, predecir, generar, decidir, optimizar |
| Paradigma | Supervisado, no supervisado, semi y autosupervisado, refuerzo |
| Modalidad | Tabla, texto, imagen, audio, tiempo, grafo, multimodal |
| Tarea | Clasificación binaria, multiclase u ordinal, regresión, segmentación, anomalías, ranking, pronóstico, recomendación |
| Familia | Estadística, probabilística, lineal, kernel, árboles, boosting, redes neuronales, modelos fundacionales |
| Entrenamiento | Desde cero, transferencia, ajuste fino, pseudoetiquetas, aprendizaje activo |
| Combinación | Voting, bagging, promedios ponderados, stacking, blending, cascadas, mezcla de expertos |
| Operación | Offline, batch, streaming, tiempo real, edge |

Deep learning cruza varios paradigmas. Evaluar tamaño efectivo de muestra, modalidad, señal, calidad de etiquetas, modelos preentrenados disponibles, autorizaciones y cómputo. Evitar umbrales universales por número de filas.

## Ejemplo hipotético de fraude

Con dos millones de operaciones y 30 000 revisadas, la cobertura de etiquetas es 1,5 %. Investigar primero por qué fueron elegidas. Si las revisiones se concentraron en alertas previas, estimar el desempeño poblacional exige validación adicional. Las operaciones sin revisar conservan estado desconocido.

| Ruta | Hipótesis y condición |
|---|---|
| Reglas, logística y boosting | Estimar pérdida esperada bajo la capacidad real de revisión |
| Isolation Forest y autoencoder | Detectar patrones raros y estimar su utilidad en una muestra revisada |
| Semisupervisado | Probar pseudoetiquetas solo en entrenamiento y comparar sobre etiquetas reales independientes |
| Grafos | Exigir relaciones disponibles al momento de decidir |
| Aprendizaje activo | Priorizar revisiones informativas y preservar una muestra independiente |
| Stacking | Combinar señales si los errores son complementarios y la latencia lo permite |

## Ejemplo de precios ordinales

Comparar reglas, modelo ordinal y boosting. Probar embeddings de texto sanitizado y agrupaciones geográficas ajustadas por fold. Ensayar stacking con predicciones fuera de fold, calibrar y estimar el costo de enviar casos inciertos a revisión. Conservar la solución simple si el beneficio adicional no compensa el costo operativo.

## Diagnóstico inicial del ejemplo de fraude

| Campo | Lectura inicial |
|---|---|
| Objetivo | Reducir pérdidas esperadas bajo capacidad limitada de revisión |
| Volumen | 2 000 000 de transacciones, 30 000 con etiqueta y 1 970 000 sin revisar |
| Cobertura | 1,5 % etiquetado. La prevalencia poblacional de fraude sigue sin conocerse |
| Modalidades | Tabla y secuencia temporal. Grafo condicionado a relaciones históricas disponibles |
| Incógnitas | Selección de revisiones, duración hasta etiqueta definitiva, costos, capacidad diaria y latencia |
| Primera acción | Reconstruir política vigente y diseñar una muestra de evaluación independiente |

### Portafolio ilustrativo antes del primer entrenamiento

| ID | Ruta | Prioridad y costo relativo | Razón para avanzar o detenerse |
|---|---|---|---|
| EXP-001 | Reglas vigentes | Alta, muy bajo | Cuantificar referencia y volumen de revisiones |
| EXP-002 | Regresión logística | Alta, bajo | Medir señal lineal e interpretabilidad |
| EXP-003 | LightGBM | Alta, bajo | Contrastar interacciones bajo el mismo protocolo |
| EXP-004 | Isolation Forest | Alta, bajo | Buscar alertas complementarias revisables |
| EXP-005 | Pseudoetiquetas | Media, medio | Proseguir si mejoran resultados sobre etiquetas reales reservadas para validación |
| EXP-006 | Autoencoder | Media, medio | Comparar la representación con alternativas de menor costo |
| EXP-007 | Stacking | Media, medio | Requiere predicciones fuera de fold y errores complementarios |
| EXP-008 | Red de grafos | Condicional, alto | Descartar si las relaciones aparecen después de la decisión |

Si la muestra revisada solo cubre alertas previas, el primer hito es estimar el sesgo de selección. Mientras falte evidencia representativa, las métricas de ese subconjunto describen únicamente los casos revisados. El [grafo dinámico](workflows.md) puede abrir una rama de etiquetado y suspender comparaciones poblacionales.
