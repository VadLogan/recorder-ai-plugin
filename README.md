# Recorder AI plugin for Claude Code

Hands a screen recording made with [Recorder AI](https://github.com/VadLogan/recorder-ai) (screen, voice, clicks; macOS) to Claude Code, which implements and tests the task it shows. Everything stays local.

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

If the project has no tests, the agent doesn't add a framework on its own: it stops after the change and recommends a test setup.

## Development

The server path defaults to `/Applications/Recorder.app/Contents/Resources/recorder-mcp`; set `RECORDER_MCP` to another executable to override it. Try the plugin from a checkout with `claude --plugin-dir .`. Step-by-step local install (server from source, no Recorder.app): `docs/local-setup.md` in the root `recorder-ai` folder.

Evals for each skill are in `skills/*/evals/` (the `claude plugin eval` layout).
