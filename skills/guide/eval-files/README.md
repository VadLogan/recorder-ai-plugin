# Eval files

`signup-app/` is not part of the plugin. It is a tiny test project for the `guide` skill's evals, and `/recorder:guide` never uses it for real users.

The evals run the skill on the sample guide from recorder-ai-mac (`schema/fixtures/sample-guide`). That guide shows a signup page with two marks:

1. A click on the "Create account" button: make it blue.
2. A drawing around the error text: show "Password must be at least 8 characters" under the password field.

To check that the skill really fixes what a guide points at, it needs code matching that page, so this app has the button, the password check and a test. Each case in `../evals/` copies it into a fresh folder (`place-files.sh`), runs the skill, and the graders check the result.

It is shared by every case, so a change to the app changes all of them. Keep it in step with the sample guide.
