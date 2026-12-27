# Implementation plan · Community readiness

## Summary

Use the [community spec](spec.md) to guide a documentation-only contribution path and a research proposal. Keep the existing [roadmap](../README.md) as the capability index.

## Technical context and constitution check

Use Markdown for the root guides and pull request template, and Markdown with YAML front matter for issue templates. Ask for synthetic examples and reproducible results. Direct sensitive reports away from public threads. Keep model review independent of code acceptance.

## Project structure and validation

1. Link the root contribution guide to governance, conduct, security, and relevant specs.
2. Create four issue templates under `.github/ISSUE_TEMPLATE/` and one pull request template under `.github/`.
3. Parse front matter locally, check relative links, and inspect the documentation and research paths. Record limitations in the [task list](tasks.md).
4. Leave licensing, repository settings, hosted template checks, and publication to an owner-authorized release step.
