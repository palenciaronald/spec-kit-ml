# Contributing to Spec Kit ML

Start with the [roadmap](specs/README.md), the [constitution](constitution.md), and the [code of conduct](CODE_OF_CONDUCT.md). The project license is still undecided. Please raise any questions about the terms for a contribution before submitting it.

## Pick a first contribution

- **Documentation** — Find a proposed capability that reads like a verified result. Suggest wording that distinguishes the two and link to the relevant spec.
- **Research** — Propose a synthetic example that exposes selection bias in [problem discovery](specs/002-problem-discovery/spec.md). Explain which claim the example would invalidate.
- **Testing** — Add a clean control alongside a leakage case in the [runtime plan](specs/007-runtime/plan.md). Show how the control detects false alarms.

Search existing issues first. For a new proposal, describe the decision it changes, alternatives, and how to test it. Follow [SECURITY.md](SECURITY.md) for vulnerabilities. Keep private data, prompts, credentials, and customer artifacts out of public reports and commits.

## Prepare a change

1. Work on a topic branch from the agreed base. External contributors can use a fork. Check the target branch with the maintainer for work in progress.
2. Write public artifacts in English. Link the relevant spec and acceptance criterion. For a new capability, derive a plan and tasks from the spec using the project’s Spec Kit templates. Record scope changes and revisit affected checks.
3. Use relative paths, synthetic fixtures, and explicit seeds. When editing an agent or skill, update its canonical source and regenerate affected adapters.
4. Run the relevant checks. For documentation, check links and run `git diff --check`. For runtime changes, use Python and uv from the repository root.

```sh
uv run pytest
uv run ruff check .
```

5. Open a focused pull request. Include commands, results, skipped checks, and limitations. For experiments, include the split policy, baseline, and evidence behind each claim. Review generated content and disclose AI assistance when required by the project or assessment.

See [governance](GOVERNANCE.md) for review and decision responsibilities.
