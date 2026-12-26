# El ciclo de experimentación, corazón del harness

El objetivo de cada vuelta es resolver una incertidumbre que cambie una decisión. El resultado puede ser una mejora medible, una hipótesis descartada o una limitación de datos. Los tres resultados se registran para que otro agente pueda continuar sin repetir trabajo.

```mermaid
flowchart TD
    A[Leer objetivos, baseline e intentos anteriores] --> B[Formular hipótesis falsable]
    B --> C[Definir cambio, comparación y umbrales]
    C --> D{¿Protocolo válido y cuota suficiente?}
    D -->|Corregible| C
    D -->|Sin recursos| Z[Cierre con límites y evidencia]
    D -->|Sí| E[Ejecutar en desarrollo]
    E --> F[Registrar parámetros efectivos, fallos y artefactos]
    F --> G[Comparar contra baseline y mejor candidato]
    G --> H[Analizar incertidumbre, errores y segmentos]
    H --> I{¿Qué decisión permite la evidencia?}
    I -->|Investigar otra hipótesis| B
    I -->|Cambiar datos o tarea| J[Reabrir fase cero y versionar protocolo]
    I -->|Sin mejora útil| Z
    I -->|Objetivo alcanzado| K[Congelar candidato y política de decisión]
    K --> L[Revisión independiente y evaluación final]
    L --> M[Informe, dictamen y posible promoción]
```

## Una vuelta completa en el caso de precios

El modelo confunde inmuebles de rangos distantes. La hipótesis es que atributos de ubicación disponibles al predecir reducen esos errores. El experimento conserva el estimador, los folds y la definición de costos del padre. Una búsqueda simultánea de hiperparámetros impediría atribuir la diferencia al cambio propuesto.

```yaml
experiment:
  project: ordinal-housing-demo
  id: EXP-007
  parent: EXP-004
  hypothesis: Los atributos de ubicación reducen errores entre rangos distantes
  changes: [add_location_features]
dataset:
  version: v1.2
  split_id: split-001
evaluation:
  primary_metric: quadratic_weighted_kappa
  secondary_metrics: [macro_f1, business_cost]
  comparison: paired_out_of_fold
budget:
  max_trials: 20
  max_runtime_minutes: 30
acceptance:
  min_primary_improvement: 0.01
  max_business_cost_increase: 0
restrictions:
  allow_test_access: false
```

Los números son ilustrativos. Los identificadores de experimento pertenecen a cada proyecto. El límite de intentos incluye fallos y el reloj detiene la búsqueda aunque queden intentos. Una repetición deliberada declara qué incertidumbre mide y con qué semillas.

| Resultado hipotético frente al padre | Decisión |
|---|---|
| Kappa +0,016 y costo −2 % | Pasa los umbrales. Revisar estabilidad y segmentos antes de seleccionar |
| Kappa +0,021 y costo +3 % | Rechazar bajo el protocolo vigente. Registrar qué decisiones elevaron el costo |
| Kappa +0,004 y costo estable | Conservar al padre y documentar beneficio insuficiente |
| Falta un fold o cambió la población | Marcar comparación inválida. Reparar y repetir lo afectado |

## Reglas del motor

1. **Proponer.** Buscar antecedentes por proyecto, versión de datos, particiones, código, configuración efectiva, semilla y protocolo. Identificar qué cambiará y qué permanecerá fijo.
2. **Reservar.** Estimar cómputo, tiempo, tokens y costo. Descontar las reservas de otras ramas. Conservar margen para validación y entrega.
3. **Ejecutar.** Ajustar transformaciones dentro de cada fold. Separar ajuste de hiperparámetros y medición de selección cuando corresponda, por ejemplo mediante validación anidada. Registrar fallos, cancelaciones y consumo real.
4. **Comparar.** Usar la misma población, horizonte y unidad de análisis. Medir dispersión e incertidumbre respetando grupos y tiempo. Distinguir la métrica optimizada del impacto de la política que consume la predicción.
5. **Explicar.** Descomponer errores por segmento y severidad. Considerar etiquetas deficientes, variables ausentes, inestabilidad y complementariedad antes de añadir complejidad.
6. **Resolver.** Conservar, reemplazar, combinar, solicitar datos o cerrar. Registrar el motivo y la evidencia descartada. Aplicar las reglas de parada declaradas antes de experimentar.

## Cuándo detenerse

Cerrar la búsqueda al alcanzar el objetivo acordado, agotar el presupuesto, superar la paciencia predefinida sin mejora material o encontrar un bloqueo metodológico. Distinguir «mejor observado» de «apto para promover». Si ninguna opción cumple, conservar la referencia y explicar qué información permitiría reabrir el caso.

El test reservado se usa después de congelar modelo, calibración, umbral y política. Si sus resultados inspiran una nueva hipótesis, registrar la exposición y obtener evidencia independiente para la siguiente confirmación. Una revisión humana no restablece la independencia estadística.

## Memoria y recuperación

Cada intento enlaza spec, padre, hipótesis, versión del grafo, datos, entorno, comando, estado, métricas por fold, artefactos, consumo y dictamen. Al reanudar, consultar primero el identificador de ejecución remota. Recuperar resultados finalizados, esperar tareas activas y reintentar únicamente operaciones seguras. El [grafo dinámico](workflows.md) determina qué evidencia sigue vigente.
