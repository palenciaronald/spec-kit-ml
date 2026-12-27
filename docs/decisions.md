# Initial decisions

- **Identity and isolation.** The project is called spec-kit-ml. The harness lives in its own repository, separate from the assessment that inspired it.
- **Broad scope by design.** We ruled out limiting the first release to supervised learning on tabular data. The initial assessment compares strategies and allows hybrid branches. Each capability needs its own evidence of coverage.
- **Reuse.** Delivery profiles, learning paradigms and agents are independent dimensions. Users must be able to select the technical assessment profile in their first instruction.
- **Proposed integration.** Prefer customizing Spec Kit over maintaining a full copy. Keep the core independent of Claude, Kiro and Codex. Validate compatibility before pinning versions.
- **Proposed execution model.** Start with a state machine and explicit contracts. Separate scientific planning from scheduled operations. Evaluate additional frameworks when there is evidence of a need.
- **Open questions.** Verify the availability of the specml CLI name, distribution license, supported versions, provider costs and benchmark budget. The expanded scope supersedes the earlier timeline for tabular data.

## First implementation

- GitHub Spec Kit owns the specification lifecycle. Use its native template composition, extension commands and workflow runner. Keep the Python CLI narrowly focused on experiments.
- The first integration targets this checkout and Specify 1.4.7. Generated client files and local runs stay outside version control. The editable sources and [setup instructions](integration.md) travel with the project.
- Reuse role responsibilities through sixteen role definitions. Keep the wider role catalog as a design proposal. Use read-only handoffs while tool and MCP policies remain open.
- English is the canonical language for public artifacts. REVIEW denotes the intermediate gate state.
