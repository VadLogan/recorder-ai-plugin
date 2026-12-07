# recorder-ai-plugin

Claude Code plugin `recorder` (marketplace `recorder-ai`): skills `last` and `list` in `skills/`, MCP server config in `.mcp.json`.

- Specs and status live in the root control plane (`../` when checked out under `recorder-ai/`): `features/<id>-<slug>/spec.md`. The contract the skills depend on (MCP tools `list_recordings`, `get_recording(id?)`) is implemented in `recorder-ai-mac/mcp`; don't rely on anything it doesn't return.
- No bugs here: changes are improvements, via a feature branch `feature/<id>-<slug>` and a PR to `main`.
- Edit skills with the skill-creator loop; evals are in `skills/*/evals/` (`claude plugin eval` layout). Check with `claude plugin validate .`.
