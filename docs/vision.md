# De un problema abierto a alternativas evaluables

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
