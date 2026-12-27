# Integration tasks

- [x] T001 Inspect CLI version, built-in manifests and workflow step types.
- [x] T002 Install the local preset and extension and verify template composition.
- [x] T003 Initialize in a temporary checkout, edit a generated template, switch between runtime and community specs, and verify the edit remains.
- [ ] T004 Validate upgrades and installation across other client integrations.

See [setup](../../docs/integration.md). The local smoke test used 1.4.7, preserved an appended template line and resolved both feature directories.

- [X] T005 Wire the native commands, approval gates and ML template additions.
- [X] T006 Check template composition and validate workflow entry without launching a paid client.

Specify 1.4.7 parsed the workflow and paused at authorize (32c19338). Both plan-template and tasks-template resolved their appended ML sections. Live agent steps were not launched.
