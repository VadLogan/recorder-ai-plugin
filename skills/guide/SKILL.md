---
name: guide
description: Implement a Recorder AI guide: marks the user clicked, drew or labelled on screen with Recorder's Guide mode, each with a still and what to change there. Loads the latest guide, or the one whose id is given, through the recorder MCP server's get_guide tool (all marks, or only the mark numbers given), changes the code for each mark, verifies with unit tests and reports each finished mark done with mark_guide_done. Use whenever the user types /recorder:guide, says "do my guide", "do the marks I made", "implement mark 2", or otherwise refers to a Recorder guide as the source of a task, even without naming the skill. Pass "lazy" to work without questions.
argument-hint: "[last | guide-id] [mark numbers] [lazy]"
---

# Task from a guide

The user pointed at things on screen with Recorder's Guide mode: for each **mark** (a click, a drawing around something, or a typed label) they said or typed what should change there ("make this button blue", "this should say …"). Each mark is one instruction with one still of the screen. The guide is the spec. Your job is to turn each mark into a correct, tested code change in the current project, then tell Recorder which marks are done.

Arguments: `$ARGUMENTS`
- `last`, or nothing → the latest guide. A 26-character id (ULID, e.g. `01JEB7A3K5M2P8R4T6V9W1X3YZ`) → that guide.
- Whole numbers (`2`, `2 3`) → only those marks.
- The word `lazy` → lazy mode (see step 3). Anything else is extra context from the user; treat it as part of what they said.

## 1. Load the guide

Just before loading, read the clock with `date +%s` in Bash and keep the value.

Call `get_guide` from the `recorder` MCP server (full name like `mcp__plugin_recorder_recorder__get_guide`, or `mcp__recorder__get_guide` when the server was added by hand), with `id` if one was given and `marks` as a list of integers if numbers were given (`[2, 3]`).

- **"No guides yet"** → tell the user to make one with Recorder (Guide in the capture bar) and stop.
- **Tool missing or the server fails to start** → tell the user the plugin can't reach Recorder: install Recorder.app in /Applications, or set `RECORDER_MCP` to the server binary, then restart Claude Code. Stop.
- **Any other tool error** (not a guide id, unknown mark number, still processing, "update Recorder") → pass it on as is and stop.

Don't print the images' data or re-dump the tool output; the user made the guide and has seen it.

Open your first reply after loading with one line, `🤖 Opened guide “<title>” (<done> of <N> done) · read in <m:ss>, ~<n> tokens.`, e.g. `🤖 Opened guide “Blue button” (1 of 3 done) · read in 1:05, ~5.1k tokens.`, then go on with what you understood (step 2). Once per task, not on later turns.
- Title and progress come from the header `get_guide` prints first (`🤖 Recorder guide · “<title>”`, then `<N> marks · <done> of <N> done`).
- `read in` is the time from the clock reading before loading to a second `date +%s` reading taken once you understand the marks (end of step 2, before any question or code change), as m:ss.
- The tokens come from the line `About <n> tokens in this result (estimate).` at the end of the tool's text block, shortened: under 1000 as is (`~640`), otherwise in thousands with one decimal (`5120` → `~5.1k`). If there is no such line (older Recorder), leave out `, ~<n> tokens`.

**Which marks to do.** Numbers given → exactly those, even ones already marked done (the user is asking again). No numbers → every mark that is `not done`; list marks already done as "already done, skipped", don't redo them. If no mark is left to do, say so and stop.

## 2. Understand each mark

For each mark the tool gives:
- **Fix**: the instruction. Do what it says; it is the user's final word for this mark.
- **Said / Typed**: the user's own words, for context. They can clear up a short or ambiguous fix, but where they disagree with the fix, the fix wins. Speech recognition makes mistakes with names and code identifiers; check odd words against the still.
- **Where**: `click at (x, y)` or `label at (x, y)` is a point; `drawing around (x1, y1) → (x2, y2)` is a box. Coordinates are points from the target's top-left; multiply by the px-per-pt scale `get_guide` prints to place them on the still. The **element** (`button “Create account”`) is the accessibility element under the mark, when known: the strongest clue to what "this" is.
- **Still**: the whole target when the mark was made. Read visible text near the point or inside the box: labels, captions, messages. These are your search terms.

Then find it in the code: search the project for the element's label and the text you read on the still near the mark. If the visible text isn't in the source (translations, generated text), search for nearby or partial strings, then follow the data. Read enough of the surrounding code to know the actual cause before changing anything. Marks often show a symptom; fix the cause.

Marks are separate instructions. Two marks can touch the same file; keep their changes apart in your head so each can be reported on its own.

## 3. Confirm or assume

**Default mode.** Before your first edit, send the user a short "Task as I understand it" message, one entry per mark. Always write it, even when nothing is unclear: it is how the user checks you read their marks right before code changes.
- **Mark n**: what to change (from the fix), where on screen (the element, or the text near the point or box, citing the still), and where in the code (files you found).

Then ask about what is genuinely unclear in a mark: a fix with two plausible readings, a value the user didn't state ("blue": which blue, when the project has a palette), a point you can't map to code. Ask only questions whose answer would change what you build, all at once, at most a few. Don't ask what reading the code can answer. If nothing is unclear, say so and go straight on; the user already gave the instructions once.

**Lazy mode** (`lazy` in the arguments). Don't ask; take the most likely reading of each unclear point and keep going. Note each choice as you make it, with its mark number: the final report must list every assumption. Lazy mode removes questions, not care: the same reading of the code, the same fix of the cause, the same tests.

## 4. Implement

Make the change each chosen mark asks for, in the project's own style, and nothing beyond it. Don't touch marks that weren't chosen, even if you see what they ask. If a fix states exact wording or placement, match it. Unrelated problems go into the report, not into the diff.

If a mark can't be done (you can't find the UI in this project, it needs something outside the code), skip it, keep going with the others, and say why in the report.

## 5. Verify with unit tests

First find out how this project tests: a test script in package.json, a Makefile target, pytest/jest/vitest/bun/go/cargo/xcodebuild config, or a tests folder.

**The project has tests:**
1. Add or update a unit test for each mark whose behaviour a test can see (for a bug: a test that would have failed before your fix).
2. Run the relevant tests, and the whole suite if it's reasonably fast.
3. If something fails, fix it and run again. Don't claim success on tests you didn't run.

**The project has no tests:** don't invent a test framework or add dependencies on your own. Keep your changes, then write a recommendation: which framework fits this stack and why, the command to add it, where tests would live, and the first test you'd write. Say clearly that the changes are not verified by tests.

A unit test often can't see a visual result (colour, layout, position). For such a mark, say what the test covers, if anything, and that the look still needs checking in the app.

## 6. Mark done

Call `mark_guide_done` once with the guide's `id` (from the `Guide <id>` line of `get_guide`) and the numbers of the marks you **finished**: the change is made and the tests you ran pass (a visual-only mark with its code change in place counts as finished; say in the report that its look is unchecked). Never include a mark you skipped, couldn't do, or whose tests fail. If none is finished, don't call it. This is the only write to Recorder the skill makes; never call it with `done: false`.

## 7. Report

End with a short report:

```
## Guide: <title>
Mark <n>: done | not done: <why> | already done, skipped
  <what changed, one line>
Changed: <files, one line each on what changed and for which mark>
Tests: <command> → <result> (<new/updated test names>)   | or: no tests in this project, see recommendation
Marked done in Recorder: <mark numbers> | none
Assumptions: <lazy mode: every assumption, with its mark number, one per line; default mode: answers you got, or "none">
Not checked: <e.g. how mark 1's colour looks in the browser; omit if nothing>
```
