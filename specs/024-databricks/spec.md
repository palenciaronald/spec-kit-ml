# 024 · Integración con Databricks

Estado inicial · Propuesta vinculada a 007, 008, 016, 018 y 023.

## Objetivo

Permitir que un proyecto use Databricks para datos, entrenamiento, evaluación y operación batch. El perfil de entrega y la estrategia de aprendizaje se eligen independientemente del entorno. Una prueba técnica puede ejecutarse localmente y generar un plan de despliegue revisable para Databricks.

## Contrato propuesto

| Capacidad | Responsabilidad del adaptador |
|---|---|
| Descubrimiento | Comprobar identidad, permisos, catálogo, esquema, cómputo y límites antes de ejecutar. Informar capacidades ausentes. |
| Datos | Resolver referencias de Unity Catalog y fijar la versión de tablas Delta de entrada. Mantener las filas en el entorno autorizado. |
| Planificación | Traducir el grafo del harness a tareas de Lakeflow Jobs mediante Declarative Automation Bundles. Separar desarrollo y producción. |
| Ejecución | Enviar, consultar, cancelar y reanudar mediante un identificador persistido. Evitar duplicar un entrenamiento tras perder conexión. |
| Evidencia | Relacionar spec, commit, dataset, particiones, ejecución de Job, run de MLflow, métricas y artefactos. |
| Registro | Registrar el candidato en Models in Unity Catalog. Vincular aprobación al nombre completo, versión y destino. Conservar la versión anterior para rollback. |
| Operación | Puntuar un lote con versión fija, verificar paridad y emitir métricas de monitoreo. Evaluar Model Serving como extensión posterior. |

## Primera entrega verificable

1. Generar localmente un plan de entrenamiento y scoring con datos sintéticos. El modo de planificación no requiere credenciales ni crea recursos.
2. Probar con un cliente simulado los casos de permisos insuficientes, reintento, cancelación y aprobación de otra versión. Bloquear ejecución remota si el proyecto deshabilita la nube.
3. En un workspace de desarrollo autorizado, validar el bundle, ejecutar un Job acotado y recuperar evidencia desde MLflow. Comparar predicciones con el caso local dentro de la tolerancia del protocolo.
4. Simular una promoción concurrente y un fallo de scoring. Comprobar que se utiliza la versión aprobada y que el rollback restaura la anterior.

## Límites

Usar autenticación externa al repositorio. No guardar tokens ni filas privadas en prompts, manifests o logs. Exigir autorización de destino y presupuesto antes de desplegar. Si Unity Catalog no está disponible, explicar qué funciones quedan bloqueadas. Mantener el entorno local operativo sin instalar el SDK de Databricks.

## Referencias oficiales

- [Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/)
- [Ciclo de vida de modelos en Unity Catalog](https://docs.databricks.com/aws/en/machine-learning/manage-model-lifecycle/)
