# Constitución inicial de Spec Kit ML

1. **Decisión y valor.** Documentar usuario, decisión, intervención, costo del error y alternativa actual. Admitir como resultado válido una regla simple, una recomendación de recolectar datos o detener el proyecto.
2. **Integridad científica.** Acordar hipótesis, unidad de análisis, métricas y protocolo antes de comparar. Aislar entidades, tiempo y duplicados según el caso. Ajustar transformaciones dentro del entrenamiento de cada fold. Registrar toda exposición del test. Una partición observada conserva ese historial al subdividirse.
3. **Comparabilidad.** Mantener un baseline y particiones comunes cuando las tareas sean comparables. Declarar incertidumbre, segmentos, condiciones y supuestos. Justificar complejidad adicional con evidencia.
4. **Reproducibilidad.** Identificar datos, código, entorno, semillas, configuración efectiva, modelos y métricas. Declarar fuentes de no determinismo y tolerancias. Comprobar la ejecución desde un entorno limpio.
5. **Gobierno.** Aislar datos originales y secretos, minimizar accesos y aplicar presupuestos fuera del agente. Respetar restricciones de cada enunciado, incluyendo uso y declaración de IA. Vincular aprobaciones al artefacto exacto y al destino.
6. **Evidencia.** Rastrear requisito, tarea, ejecución, artefacto y decisión. REVISAR exige corrección o aclaración. NO-GO bloquea dependientes. El orquestador no puede cambiar el dictamen sin nueva evidencia y reevaluación.
7. **Operación.** Compartir lógica de inferencia entre interfaces. Verificar paridad, degradación, trazabilidad y recuperación. Definir responsables de seguimiento y retiro.
8. **Evolución.** Versionar políticas. Si una spec cambia el protocolo, registrar impacto, actualizar contratos y repetir verificaciones afectadas. Revisar cambios del propio harness con casos de regresión.
