# Recorder AI plugin for Claude Code

Hands a screen recording made with [Recorder AI](https://github.com/VadLogan/recorder-ai) (screen, voice, clicks; macOS), or a guide (marks you clicked or drew on screen, each with what to change), to Claude Code, which implements and tests the task it shows. Everything stays local.

## Install

Install Recorder.app in /Applications first (the MCP server ships inside it), then in Claude Code:

```
/plugin marketplace add VadLogan/recorder-ai-plugin
/plugin install recorder@recorder-ai
```

## Use

| Command | What it does |
| --- | --- |
| `/recorder:last` | Latest recording → the agent states the task, asks only what the recording leaves unclear, implements it, verifies with unit tests, reports. |
| `/recorder:last lazy` | Same, without questions; the report lists every assumption it made. |
| `/recorder:last <id>` | A specific recording. |
| `/recorder:list` | Pick a recording from the list, then as `last`. |
| `/recorder:guide` | Latest guide → the agent states the task per mark, asks only what is unclear, implements the marks not done yet, verifies with unit tests, reports each mark and marks the finished ones done in Recorder. |
| `/recorder:guide last 2` | Only mark 2 of the latest guide (several: `2 3`). Named marks are done even if already marked done. |
| `/recorder:guide <id> [marks] lazy` | A specific guide; `lazy` works without questions and lists its assumptions. |

If the project has no tests, the agent doesn't add a framework on its own: it stops after the change and recommends a test setup.

Make a guide with Guide in Recorder's capture bar. `/recorder:last` and `/recorder:list` only see recordings; `/recorder:guide` only sees guides. Marking marks done is the only thing the plugin writes to Recorder.

## Development

The server path defaults to `/Applications/Recorder.app/Contents/Resources/recorder-mcp`; set `RECORDER_MCP` to another executable to override it. Try the plugin from a checkout with `claude --plugin-dir .`. Step-by-step local install (server from source, no Recorder.app): `docs/local-setup.md` in the root `recorder-ai` folder.

Evals for each skill are in `skills/*/evals/` (the `claude plugin eval` layout).
