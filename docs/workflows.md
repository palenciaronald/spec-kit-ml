# Workflows dinámicos y combinación de modelos

El [diagnóstico](vision.md) genera alternativas. El orquestador construye un grafo de dependencias por versión del plan. El [ciclo experimental](experimentation.md) modifica ese plan entre iteraciones. Cada versión conserva un grafo acíclico ejecutable y una explicación de sus diferencias con la anterior.

## Ramas que pueden coexistir

```mermaid
flowchart TD
    A[Objetivo y diagnóstico] --> B[Contrato de datos y particiones]
    B --> C[Diseño experimental y baseline]
    C --> D[Supervisado]
    C --> E[No supervisado]
    C --> F[Semisupervisado]
    C --> G[Deep learning o transferencia]
    D --> H[Validación por folds]
    E --> I[Estabilidad y utilidad de grupos]
    F --> J[Validación con etiquetas reales]
    G --> K[Desempeño y costo de inferencia]
    H --> L[Registro de candidatos y señales]
    I --> L
    J --> L
    K --> L
    L --> M[Evaluar modelos individuales]
    L --> N[Ensayar combinación compatible]
    M --> O[Comparación sobre una decisión común]
    N --> O
    O --> P[Impacto de negocio y revisión independiente]
```

Cada rama es opcional. Las cajas muestran unidades de trabajo que pueden compartir técnicas. Una red semisupervisada puede ser un solo nodo. Si el objetivo es segmentar, la rama de estabilidad puede llegar directamente a revisión. Para usar segmentos como features de un clasificador, ajustar el agrupamiento dentro de cada fold y evaluar la tarea final. Una métrica de clustering y una de clasificación tienen significados diferentes.

## Cómo construir y cambiar el plan

1. Traducir requisitos a salidas obligatorias y determinar qué tareas las producen. Declarar entradas, permisos, costo máximo, criterio de éxito y estrategia de recuperación de cada nodo.
2. Filtrar capacidades por datos disponibles al decidir, etiquetas, cómputo y permisos. Conservar alternativas descartadas con la condición que permitiría reconsiderarlas.
3. Validar que cada dependencia tiene productor, que los contratos coinciden, que no hay ciclos y que existe presupuesto. Lanzar ramas independientes en paralelo solo cuando sus cuotas conjuntas lo permitan.
4. Al recibir nueva evidencia, proponer una diferencia de grafo con nodos agregados, retirados o invalidados. Guardar la versión anterior y comprobar los controles afectados.
5. Reutilizar artefactos cuyo origen, entradas, código, entorno y protocolo sigan siendo compatibles. Conservar en el historial los resultados invalidados y excluirlos de la selección vigente.

| Cambio observado | Cambio en el grafo | Evidencia que se conserva |
|---|---|---|
| LightGBM mejora poco y tarda demasiado | Sustituirlo por logística o un árbol menor y medir latencia | Datos, particiones y resultados comparables |
| Dos candidatos fallan en segmentos distintos | Añadir prueba de ensamble y evaluación por segmento | Predicciones compatibles fuera de fold |
| Llegan nuevas etiquetas | Versionar dataset, revisar selección y regenerar folds afectados | Resultados previos como antecedentes |
| Se detecta información futura | Bloquear descendientes, corregir variables y repetir ajuste | Auditorías y ramas independientes verificadas |
| Se agota la cuota de GPU | Detener rama costosa, evaluar CPU o cerrar | Candidatos ya validados |
| Solo cambia el formato del informe | Regenerar entregables | Modelos, métricas y dictámenes vigentes |

## Estrategias de combinación

| Estrategia | Cuándo probarla | Qué comprobar |
|---|---|---|
| Voting duro | Clasificadores que emiten clases | Empates, desbalance y costo de errores |
| Voting suave o promedio ponderado | Probabilidades o valores en la misma escala | Calibración y pesos aprendidos en desarrollo |
| Bagging | Estimadores de alta varianza | Estabilidad y costo de múltiples modelos |
| Boosting | Corrección secuencial de errores | Sobreajuste y parada temprana |
| Stacking | Señales complementarias y suficientes ejemplos | Predicciones fuera de fold para el metamodelo |
| Blending | Hay una partición separada para aprender la mezcla | Independencia del ajuste y evaluación posterior |
| Mezcla de expertos | Segmentos con comportamiento diferente | Rendimiento del selector y cobertura por segmento |
| Cascada | Un modelo barato resuelve casos fáciles | Latencia de cola y errores derivados al segundo modelo |
| Híbrido | Señales de distintos paradigmas | Disponibilidad temporal, escala y aporte incremental |

## Ejemplo de composición para precios ordinales

```mermaid
flowchart LR
    A[Inmuebles de desarrollo] --> B[Variables tabulares]
    A --> C[Texto con precios enmascarados]
    A --> D[Ubicación]
    A --> E[Atributos estructurales]
    D --> H[Clustering geográfico por fold]
    H --> F[LightGBM]
    B --> F
    C --> G[Embeddings y red neuronal]
    E --> I[Modelo ordinal]
    F --> J[Predicciones fuera de fold]
    G --> J
    I --> J
    J --> K[Metamodelo de stacking]
    K --> L[Calibración independiente]
    L --> M[Predicción o revisión humana]
```

Para cada fold externo, construir predicciones internas fuera de fold sobre su porción de entrenamiento. Cada fila que recibe el metamodelo procede de modelos que no entrenaron con esa fila. Reajustar los modelos base dentro del entrenamiento externo para puntuar el fold externo. Reservar datos de desarrollo independientes o aplicar validación cruzada adicional para calibrar y seleccionar umbrales sin usar el fold externo de evaluación.

Comparar el ensamble con el mejor candidato individual bajo idéntica política de evaluación. Medir errores compartidos, beneficio por segmento, calibración, latencia, memoria y costo de operación. Retirar cada componente por turno para estimar su aporte. Si la ganancia no compensa el costo, registrar el descarte y conservar el modelo individual.

## Cambio en producción

La selección experimental genera un candidato. Promoverlo exige identificar versión exacta, datos, aprobación y destino. Verificar la versión realmente servida con una predicción de control, conservar el champion anterior y restaurarlo si falla la verificación. La [integración con Databricks](../specs/024-databricks/spec.md) aplica el mismo contrato a ejecuciones remotas.
