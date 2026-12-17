# recorder-ai-plugin

Claude Code plugin `recorder` (marketplace `recorder-ai`): skills `last`, `list` and `meeting` in `skills/`, MCP server config in `.mcp.json`.

- Specs and status live in the root control plane (`../` when checked out under `recorder-ai/`): `features/<id>-<slug>/spec.md`. The contract the skills depend on (MCP tools `list_recordings`, `get_recording(id?, marks?)`, `mark_recording_done(id, marks, done?)`, `list_meetings`, `get_meeting(id?)`) is implemented in `recorder-ai-mac/mcp`; don't rely on anything it doesn't return.
- No bugs here: changes are improvements, via a feature branch `feature/<id>-<slug>` and a PR to `main`.
- Edit skills with the skill-creator loop; evals are in `skills/*/evals/` (`claude plugin eval` layout). Check with `claude plugin validate .`.
- Every PR to the plugin bumps `version` in `.claude-plugin/plugin.json` once (Claude Code only offers `/plugin` → update when the version changes). Before bumping, ask the owner which type the change is, and don't pick it yourself:
  - `feature` → minor (`0.2.0` → `0.3.0`)
  - `bug` or `rest` (wording, evals, docs, config) → patch (`0.2.0` → `0.2.1`)
  - Major bumps only when the owner asks.
  The commit that bumps it is titled `<new version>:<type>: <summary>`, e.g. `0.3.0:feature: 🤖 first-reply line in last skill`.
