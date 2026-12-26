# spec-kit-ml
An agentic, spec-driven engineering harness for the entire Machine Learning lifecycle, from problem discovery to production and continuous improvement.

## Spec Kit ML

El harness parte de una decisión que alguien necesita tomar. Investiga si ML aporta valor, propone alternativas, ejecuta experimentos comparables y conserva la evidencia que permite aprobar, revisar o retirar una solución.

**Estado inicial · Diseño y especificaciones.** El repositorio aún no incluye una CLI instalable, agentes ejecutables ni integración con GitHub Spec Kit. El alcance incluye desde el inicio aprendizaje supervisado, no supervisado, semi y autosupervisado, deep learning y soluciones híbridas. Cada capacidad tendrá pruebas independientes.

## Cómo funciona el harness

El [ciclo de experimentación](docs/experimentation.md) es el centro del diseño. Cada vuelta debe explicar qué se aprendió, qué cambia y por qué vale la pena continuar o detenerse.

```mermaid
flowchart LR
    A[Diagnóstico] --> B[Alternativas]
    B --> C[Grafo dinámico]
    C --> D[Experimentos]
    D --> E[Análisis de errores]
    E -->|Cambiar o combinar modelos| C
    E -->|Reformular problema| A
    E -->|Candidato listo| F[Revisión independiente]
    F --> G[Operación y monitoreo]
    G -->|Nueva evidencia| A
```

El [diseño de workflows dinámicos](docs/workflows.md) describe cómo sustituir modelos, combinar señales y decidir qué resultados siguen vigentes.

## Guía de lectura

1. [Visión, razonamiento y ejemplos](docs/vision.md)
2. [Arquitectura y contratos de ejecución](docs/architecture.md)
3. [Catálogo de agentes, skills y perfiles](docs/catalog.md)
4. [Perfil de prueba técnica y caso de referencia](docs/technical-assessment.md)
5. [Evaluación del harness](docs/evaluation.md)
6. [Hoja de ruta con 24 especificaciones](specs/README.md)
7. [Configuración de ejemplo](examples/project.yaml) e [historial de decisiones](docs/decisions.md)
8. [Análisis integral del proyecto y decisiones pendientes](docs/analisis-proyecto.md)

Para continuar el desarrollo desde otro asistente, lee [AGENTS.md](AGENTS.md). La [constitución](constitution.md) define las reglas comunes.

## Experiencia prevista

La CLI propuesta se llama `specml`. Cada proyecto conservará su configuración y sus ejecuciones en su propio espacio de trabajo.

```sh
# Diseño de interfaz, todavía sin implementar
specml init --profile technical-assessment
specml discover
specml propose
specml plan
specml experiment
specml evaluate
specml review
specml deliver
```

Una sesión podría empezar con «Usa este harness para desarrollar la prueba. Lee el enunciado, identifica las restricciones y entregables, examina los datos y propón varias estrategias antes de entrenar». El perfil determina prioridades y permisos. El diagnóstico determina los métodos.

## Entornos de ejecución

[Databricks](specs/024-databricks/spec.md) es el primer adaptador remoto propuesto. El modo local se mantiene independiente.
