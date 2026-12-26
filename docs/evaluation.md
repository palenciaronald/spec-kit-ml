# Evaluación del harness

## Controles de avance

GO permite continuar. REVISAR devuelve la tarea con una acción pendiente. NO-GO bloquea las ramas dependientes. Registrar las excepciones de alcance con justificación y autor. La ausencia de evidencia obligatoria impide GO.

| Gate | Evidencia | Caso adverso |
|---|---|---|
| G0 Negocio | Decisión y criterio de éxito | Objetivo ambiguo |
| G1 Datos | Contrato, permisos y cobertura | Esquema incompatible |
| G2 Integridad | Particiones e historial de exposición | Duplicados, proxies o futuro |
| G3 Diseño | Métricas, presupuesto y baseline | Accuracy como única métrica ante desbalance crítico |
| G4 Modelado | Repetición y folds comparables | Transformación ajustada globalmente |
| G5 Evaluación | Incertidumbre, segmentos e impacto | Degradación crítica oculta en el promedio |
| G6 Producción | Paridad, latencia y recursos | Diferencia entre CLI y servicio |
| G7 Promoción | Aprobación exacta y recuperación | Candidato sustituido |
| G8 Operación | Alertas, responsables y rollback | Drift sin etiquetas tratado como caída confirmada |

## Proyectos de referencia propuestos

Usar datos sintéticos pequeños y semillas registradas para CI. Separar pruebas de integración costosas. Comparar agentes bajo los mismos casos, permisos y presupuestos, con varias repeticiones.

| Caso | Señal esperada |
|---|---|
| Precios ordinales | Detecta precio en descripción y conserva orden |
| Churn | Distingue propensión de efecto de intervención |
| Segmentación | Mide estabilidad y utilidad de grupos |
| Fraude | Identifica sesgo de etiquetado y protege validación |
| Demanda | Respeta horizontes y orden temporal |
| Imágenes | Evalúa transferencia y recursos |
| Documentos | Detecta duplicados entre particiones |
| Recomendación | Evalúa ranking con corte temporal |
| Mantenimiento | Aísla equipos y ventanas futuras |
| Multimodal | Compara ensamble frente a modelos individuales |
| Asignación de recursos | Cumple restricciones y mide valor de decisión |
| Control simulado | Evalúa recompensa y restricciones en episodios separados |

Medir éxito por tarea, detección de fugas, falsos positivos, reproducibilidad, costo de tokens y cómputo, tiempos a baseline y solución aceptable, intervenciones humanas, recuperación y cobertura de trazabilidad. Probar agotamiento de presupuesto, experimentos repetidos, interrupciones, métricas inventadas y promociones sin aprobación. Registrar resultados negativos y límites de cada evaluación.
