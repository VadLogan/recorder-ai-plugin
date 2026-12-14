---
name: list
description: Show all Recorder AI screen recordings so the user can pick one, then implement the task it shows. Calls the recorder MCP server's list_recordings tool and hands the chosen recording to the recorder:last workflow. Use whenever the user types /recorder:list, asks which recordings they have, wants an older recording rather than the latest ("the one from yesterday", "my recording about the login page"), or wants to choose between recordings. Pass "lazy" to work without questions after picking.
argument-hint: "[lazy]"
---

# Pick a recording

Arguments: `$ARGUMENTS` (the word `lazy` means lazy mode for the task; keep it for the hand-off).

1. Call `list_recordings` from the `recorder` MCP server (full name like `mcp__plugin_recorder_recorder__list_recordings`). If the tool is missing or fails, tell the user the plugin can't reach Recorder: install Recorder.app in /Applications or set `RECORDER_MCP`, then restart Claude Code. If there are no recordings, say so and suggest recording one.

2. Show the recordings newest first as a numbered list; keep the id so you can use it, but the user picks by number:

   ```
   1. The sign-up form shows undefined instead of an error — 5 Dec 14:12, 0:24, ~2.3k tokens, 1 of 2 marks done
   2. Move the Save button to the right — 4 Dec 09:30, 1:05, ~6.1k tokens
   ```

   Then ask which one to use. If the user already described which one they want ("the login one", "yesterday's"), and exactly one recording matches, say which you picked and go on without asking.

3. When the user answers (a number, an id or a description), invoke the `recorder:last` skill with the chosen id, plus `lazy` if it was given, e.g. `01JEB5R2X0Q8M4N7T9V3W6Y1ZK lazy`. That skill does the rest: loading, understanding, implementing, testing and the report. If you can't invoke it, read it from `${CLAUDE_PLUGIN_ROOT}/skills/last/SKILL.md` and follow it with that id.
