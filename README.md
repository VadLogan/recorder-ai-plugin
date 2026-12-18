# Recorder AI plugin for Claude Code

Hands a screen recording made with [Recorder AI](https://github.com/VadLogan/recorder-ai) (screen, voice, clicks and marks; macOS) to Claude Code, which implements and tests the task it shows. Everything stays local.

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
| `/recorder:last 2` | Only mark 2 of the latest recording (several: `2 3`). Named marks are done even if already marked done. |
| `/recorder:last <id> [marks] lazy` | A specific recording and marks; `lazy` works without questions and lists its assumptions. |
| `/recorder:list` | Pick a recording from the list, then as `last`. |
| `/recorder:meeting` | Latest meeting (a call recorded with Meeting in the capture bar) → a report in `meetings/<date>-<slug>.md`: one part per topic, each a bug, feature, improvement, desire or goal, with an owner, quotes and instructions, plus the same report as a page (`.html` next to it) that opens in the browser; then asks which parts to start. Changes no code until you pick one. |
| `/recorder:meeting <id> lazy` | A specific meeting; `lazy` writes the report and page without questions or opening the page, starts nothing and lists its assumptions. |

A recording with marks (a click or drawing you made while recording, with words said then or written after, or none yet) is done per mark: the agent states the task per mark, implements the marks not done yet, verifies with unit tests, reports each mark and marks the finished ones done in Recorder. Marking marks done is the only thing the plugin writes to Recorder.

If the project has no tests, the agent doesn't add a framework on its own: it stops after the change and recommends a test setup.

## Development

The server path defaults to `/Applications/Recorder.app/Contents/Resources/recorder-mcp`; set `RECORDER_MCP` to another executable to override it. Try the plugin from a checkout with `claude --plugin-dir .`. Step-by-step local install (server from source, no Recorder.app): `docs/local-setup.md` in the root `recorder-ai` folder.

Evals for each skill are in `skills/*/evals/` (the `claude plugin eval` layout).
