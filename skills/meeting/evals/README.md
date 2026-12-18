# Evals for /recorder:meeting

Two cases on the sample meeting from recorder-ai-mac (`schema/fixtures/sample-meeting`, id `01JEMX7Q2B4C6D8E9F0G1H2J3K`): a 1:02 call about the signup page with a bug (short password shows undefined), an improvement Me took on (blue Create account button) and an improvement that is already BL-02 in the case's `backlog.md` (keep the email). The project for each run is the `last` skill's `eval-files/signup-app` plus the case's `files/`.

- `default-triages-sample`: report, parts, owners, duplicate, then asks which to start.
- `lazy-keeps-existing-report`: no questions, an existing report is kept and the new one gets `-2`, assumptions listed.

Both also check the preview page (041) next to the report: its data has the three parts with the right owners, it has no http URL, and the reply gives its path. The page's escaping is checked without a model by `python3 skills/meeting/scripts/test_preview.py` (headless Chrome).

## Running them

`claude plugin eval` (2.1.300) won't take an eval dir inside `skills/`, and its sandbox doesn't pass `RECORDER_MCP` to the server, so run them from a scratch copy:

1. A library with the fixture: copy `sample-meeting` to `<lib>/01JEMX7Q2B4C6D8E9F0G1H2J3K`.
2. A wrapper `<wrapper>`: `#!/bin/sh` / `RECORDER_DIR=<lib> exec ~/.bun/bin/bun <recorder-ai-mac>/mcp/src/server.ts` (the MCP server from 036 or later).
3. Copy the plugin to `<copy>`, set `command` in `<copy>/.mcp.json` to `<wrapper>`, move `skills/meeting/evals` to `<copy>/evalrun/meeting/evals` and link `<copy>/evalrun/last` → `../skills/last` (the scaffold reads `../../../last/eval-files`).
4. In `<copy>`: `claude plugin eval . --eval-dir evalrun/meeting/evals --mocks off --scaffold --trust-plugin --judge-model sonnet --ablation none --allow-tools Read Glob Grep Skill Write Edit Bash mcp__plugin_recorder_recorder__get_meeting mcp__plugin_recorder_recorder__list_meetings`

Most graders point the judge at one thing (`focus: last_message`, `files`, or the report file) or are `regex` / `tool_used` checks: a `focus: trace` judge sees about 100k characters of a trace the key frames fill, and misses the final reply.

Use `--judge-model sonnet`: the default Haiku judge failed correct reports on these several-condition graders.
