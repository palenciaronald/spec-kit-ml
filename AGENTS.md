# Continuidad del proyecto

Trabaja en español con el usuario. Conserva los identificadores técnicos en inglés. Lee README.md, constitution.md, docs/decisions.md y specs/README.md antes de elegir una tarea. Este repositorio es independiente del proyecto privado que inspiró el diseño. Usa ejemplos sintéticos y rutas relativas.

## Punto de partida

La conversación de diseño quedó consolidada en docs/ y specs/. Se acordó cubrir varios paradigmas desde el inicio y permitir composiciones dinámicas. Una prueba técnica es un perfil reutilizable. Evita codificar un dataset, proveedor de agentes o paradigma como predeterminado universal.

El siguiente trabajo propuesto es la primera entrega transversal descrita en specs/README.md. Revisa el estado real en Git y las especificaciones relacionadas antes de empezar. Para cada entrega concreta, deriva plan.md y tasks.md de la spec correspondiente. Registra cambios de alcance y evidencia. No marques capacidades como verificadas por tener documentación.

## Convenciones propuestas

- Python y uv para el motor. Pruebas pequeñas con pytest, lint con Ruff. Evita cargar librerías de GPU para flujos que no las necesitan.
- Mantén una definición canónica por agente o skill y genera adaptadores para Claude Code, Codex y Kiro. Resuelve la spec activa desde el estado del proyecto.
- Antes de integrar Spec Kit, comprueba la versión y los contratos de presets, extensiones y workflows. Mantén separados los archivos generados y las fuentes editables.
- Verifica los ejemplos con datos sintéticos. Documenta comandos ejecutados, resultados y limitaciones. No publiques datos, credenciales, enunciados privados ni artefactos de clientes.
