# Perfil de prueba técnica

## Flujo de entrega

1. Leer enunciado, diccionario, plazos, restricciones de herramientas y reglas de IA. Separar obligaciones explícitas, inferencias y preguntas pendientes.
2. Crear matriz requisito → prioridad → tarea → evidencia → verificación → estado. Reservar tiempo de entrega antes de asignar presupuesto experimental.
3. Completar requisitos obligatorios, comprobar calidad, añadir diferenciadores y por último extras. Mantener controles de integridad en todos los niveles.
4. Ejecutar notebooks de inicio a fin y probar entrenamiento e inferencia en un clon limpio. Verificar que los números publicados proceden de artefactos identificables.
5. Entregar únicamente los archivos permitidos. Preparar preguntas técnicas y de negocio, alternativas descartadas, riesgos, limitaciones, explicación de métricas y registro de IA según corresponda.

| Ejemplo | Prioridad | Evidencia esperada | Prueba |
|---|---|---|---|
| REQ-001 EDA | Obligatorio | Notebook | Ejecuta desde cero |
| REQ-002 Entrenamiento | Obligatorio | CLI y modelo | Reconstruye en entorno limpio |
| REQ-003 Arquitectura | Según enunciado | PDF | Formato y alcance requeridos |
| REQ-004 Monitoreo | Diferenciador | Reporte | Detecta degradación simulada |

## Lecciones del caso de precios

El proyecto de origen combinó Spec Kit y seis roles de CRISP-DM. El flujo pasó por constitución, especificación, aclaraciones, plan, tareas, implementación, análisis y convergencia. Una primera iteración construyó el pipeline, otra amplió negocio, tracking y orquestación, y otra especificación cubrió informe y presentación. Hubo implementación y revisión entre clientes de IA diferentes.

| Hallazgo | Caso de regresión para el harness |
|---|---|
| Referencias fijas a la primera spec | Cambiar de spec y comprobar resolución dinámica en cada adaptador |
| Precios en texto libre | Inyectar proxies del objetivo y exigir detección |
| Rangos ordinales | Medir distancia del error, kappa cuadrático, recall por rango y costo |
| Configuración por defecto | Comparar parámetros efectivos con los declarados |
| Test original de 20 % observado y dividido después en 10 % de evaluación y 10 % de simulación | Heredar exposición y bloquear afirmaciones de evaluación independiente |
| Promoción con registro y copia local | Simular registros simultáneos, fallo de copia y recuperación. Verificar la versión servida |
| Aprobación por fecha | Sustituir candidato tras aprobación y exigir nueva autorización |

Se preservan los aprendizajes metodológicos. Los datasets, documentos privados, modelos y entregables de la prueba permanecen en su proyecto de origen.
