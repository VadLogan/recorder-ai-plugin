# Eval files

`signup-app/` is not part of the plugin. It is a tiny test project for the `last` skill's mark evals, and `/recorder:last` never uses it for real users.

The mark evals run the skill on the sample recording from recorder-ai-mac (`schema/fixtures/sample-recording`, id `01JEB5R2X0Q8M4N7T9V3W6Y1ZK`). That recording shows a signup page with two marks:

1. A click on the "Create account" button: "Right here, under the button, it just says undefined." (done in the fixture's `progress.json`)
2. A drawing under the password field: show "Password must be at least 8 characters" under the password field.

To check that the skill really fixes what the marks point at, it needs code matching that page, so this app has the button, the password check and a test. Each mark case in `../evals/` copies it into a fresh folder (`place-files.sh`), runs the skill, and the graders check the result.

The cases need the recorder MCP server (recorder-ai-mac `mcp/`) with `RECORDER_DIR` set to a fresh library per run, because `mark_recording_done` writes `progress.json`. Each case's `case.yaml` says which copy of the fixture it needs.

It is shared by every mark case, so a change to the app changes all of them. Keep it in step with the sample recording.

`hidden-on-purpose` is the exception: it brings its own `recording/`, a longer take of the same page with the email addresses hidden (047), and needs a server that prints the `Hidden on purpose:` line.
