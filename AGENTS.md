# Project continuity

Communicate with the user in Spanish. Write project artifacts and technical identifiers in English. Read README.md, constitution.md, docs/decisions.md and specs/README.md before choosing a task. This repository is independent of the private project that inspired the design. Use synthetic examples and relative paths.

## Starting point

The design discussions are documented in docs/ and specs/. The design supports multiple learning paradigms from the outset and allows dynamic combinations. A technical assessment is a reusable profile. Avoid hardcoding a dataset, agent provider or paradigm as a universal default.

Start with the first cross-cutting delivery described in specs/README.md. Check the actual Git state and related specifications before starting. For each concrete delivery, derive plan.md and tasks.md from its spec. Record changes in scope and supporting evidence. Documentation alone cannot establish that a capability has been verified.

## Proposed conventions

- Use Python and uv for the engine, small pytest tests and Ruff for linting. Avoid loading GPU libraries for workflows that do not need them.
- Maintain a canonical definition per agent or skill and generate adapters for Claude Code, Codex and Kiro. Resolve the active spec from project state.
- Before integrating Spec Kit, check the version and contracts for presets, extensions and workflows. Keep generated files separate from editable sources.
- Verify examples with synthetic data. Document commands, results and limitations. Never publish private data, credentials, private briefs or client artifacts.
