---
description: Run Problem Discovery with the business-understanding role before training.
---
Run bash .specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks.
Read the resolved spec, plan and tasks. For a discovery request, pass the resolved
context and authorized synthetic intake to ml-business-understanding. If role
delegation is unavailable, follow the business-understanding contract in
agents/roles.json yourself and disclose that fallback. Read the four SKILL.md
files under skills/ in the order listed in that contract. The parent executes
`uv run --locked specml discover --input examples/discovery.json` for the demo.
For a supplied synthetic case use its own JSON file. For prose, collect missing
fields first and never substitute example values. Return the brief, ranked
alternatives, cost assumptions, unanswered questions and next action. Keep
REVIEW pending. Do not fit a model or call the experiment workflow.
