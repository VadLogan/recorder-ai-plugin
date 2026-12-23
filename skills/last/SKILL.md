---
name: last
description: Implement the task shown in a Recorder AI screen recording (screen, voice, clicks and marks recorded on the user's Mac). Loads the latest recording, or the one whose id is given, through the recorder MCP server's get_recording tool (all marks, or only the mark numbers given), works out what the user showed and said, changes the code, verifies it with unit tests and, for a recording with marks, reports each finished mark done with mark_recording_done. Use whenever the user types /recorder:last, says "do what I recorded", "look at my last recording", "I recorded the bug", "do the marks I made", "implement mark 2", "watch the recording and fix it", or otherwise refers to a Recorder recording as the source of a task, even without naming the skill. Pass "lazy" to work without questions.
argument-hint: "[recording-id] [mark numbers] [lazy]"
---

# Task from a recording

The user recorded their screen while explaining a task by voice: usually a bug they saw ("this shows undefined, it should say X") or a small change ("move this button"). While recording they may also have made **marks**: clicked on something or drawn around it, and said what should change there, or written it after recording, or not yet. The recording is the spec. Your job is to turn it into a correct, tested code change in the current project, the way a good colleague would after watching the video.

Arguments: `$ARGUMENTS`
- A 26-character id (ULID, e.g. `01JEB5R2X0Q8M4N7T9V3W6Y1ZK`) → load that recording. No id → the latest.
- Whole numbers (`2`, `2 3`) → only those marks. Numbers without an id mean the latest recording (`/recorder:last 2 3`).
- The word `lazy` → lazy mode (see step 3). Anything else in the arguments is extra context from the user; treat it like part of the transcript.

## 1. Load the recording

Just before loading, read the clock with `date +%s` in Bash and keep the value.

Call `get_recording` from the `recorder` MCP server (its full name looks like `mcp__plugin_recorder_recorder__get_recording`, or `mcp__recorder__get_recording` when the server was added by hand), with `id` if one was given and `marks` as a list of integers if numbers were given (`[2, 3]`).

- **"No recordings yet"** → tell the user to record one with Recorder and stop.
- **Tool missing or the server fails to start** → tell the user the plugin can't reach Recorder: install Recorder.app in /Applications, or set `RECORDER_MCP` to the server binary, then restart Claude Code. Stop.
- **Any other tool error** (unknown id, no such mark, no marks in this recording, still processing, the newest one is being made secure, "update Recorder") → pass it on as is and stop.

Don't print the images' data or re-dump the whole tool output; the user has seen their own recording.

Once you understand the task (end of step 2), and before any question, file edit or test run, write a message to the user that opens with one line, `🤖 Watched “<title>” (<m:ss>, <n> clicks) · read in <m:ss>, ~<n> tokens.` (zero clicks: `no clicks`), e.g. `🤖 Watched “Signup error” (0:24, 3 clicks) · read in 0:42, ~8.4k tokens.`, followed by what you understood (step 3). The user watches this message while you work; it is how they see what was read and catch a wrong reading before code changes, so it is written out as text, not only kept in mind, even when you go straight on to the edits. For a recording with marks, add `(<done> of <N> marks done)` after the clicks, as the header shows it before you start: `🤖 Watched “Signup error” (0:24, 2 clicks) (1 of 2 marks done) · read in 0:42, ~8.4k tokens.` Once per task, not on later turns.
- Title, length, click count and marks done come from the tool's header (line 2 ends with ` · <done> of <N> marks done` when the recording has marks).
- `read in` is the time from the clock reading before loading to a second `date +%s` reading taken once you understand the task (end of step 2, before any question or code change), as m:ss.
- The tokens come from the line `About <n> tokens in this result (estimate).` at the end of the tool's first text block, shortened: under 1000 as is (`~640`), otherwise in thousands with one decimal (`8412` → `~8.4k`). If there is no such line (older Recorder), leave out `, ~<n> tokens`: `🤖 Watched “Signup error” (0:24, 3 clicks) · read in 0:42.`

**Which marks to do** (recording with marks only). Numbers given → exactly those, even ones already marked done (the user is asking again). No numbers → every mark that is `to do`; list marks already done as "already done, skipped" and don't redo them. If no mark is left to do, say so and stop.

## 2. Understand what was shown

The recording has these kinds of evidence. Use all of them, because each one alone is ambiguous:

- **Transcript** (timestamped): what the user wants. The words carry the intent: what is wrong, and what it *should* be. Speech recognition makes mistakes, especially with names, code identifiers and non-English words; if a word looks odd, check it against the frames.
- **Key frames** (images with time and reason): what was on screen. Read visible text carefully: labels, error messages, URLs, file names, button captions. These are your best search terms for finding the code.
- **Clicks** (time, button, point): where the user pointed. Clicks are in points from the top-left of the capture area; multiply by the px-per-pt scale that `get_recording` prints to place them on a frame. A click right before "right here" or "this" tells you what "this" is. Frames with reason `click` were taken 300 ms after a click, so they show its effect.
- **Marks** (the `## Marks` section, when there is one): each mark is one task.
  - **Fix**: the instruction. Do what it says; it is the user's final word for this mark. `Fix: (none yet: see the still)` means the user left no words for this mark: it is still a mark to do. Work out what to change from its still, its element and the transcript and frames around its time.
  - **Said / Typed**: the user's own words, for context. They can clear up a short or ambiguous fix, but where they disagree with the fix, the fix wins.
  - **Where**: `at (x, y)` is a click point; `around (x1, y1) → (x2, y2)` is the box of a drawing. Same coordinates as clicks, so the same scale places them on the mark's **still** (the image labelled `Still for mark <n>`, the screen at that moment). The element (`on button “Create account”`) is the accessibility element under the click, when known: the strongest clue to what "this" is. Read the text near the point or inside the box on the still: those are your search terms.

Line it all up by time. "It says undefined" at 11 s plus a click at 10.8 s plus the frame after it usually pins down exactly one element. With marks, the transcript and frames are context for every mark: a fix like "right here, it just says undefined" names a symptom, and the rest of the recording often says what it should be instead.

**Hidden on purpose.** A header line `Hidden on purpose: …` means the user removed secrets or personal data before handing the recording over. Areas in the images are blurred or covered, and placeholders such as `[api key]`, `[email]` or `[hidden]` stand where the text was. None of that is part of the task or a bug in the app: don't guess the value, don't ask for it, and never put a placeholder into the product as if it were the real text. If the change needs a hidden value, build the rest, leave one clearly marked place for it that doesn't show users something broken, and name that place in the report under "Not checked".

Then find it in the code: search the project for the on-screen text, labels, routes or component names you read in the frames and stills. If the visible text doesn't appear in the source (translations, generated text), search for nearby or partial strings, then follow the data. Read enough of the surrounding code to know the actual cause before you change anything. The recording shows a symptom; fix the cause.

Marks are separate instructions. Two marks can touch the same file, or even need the same fix; keep them apart in your head so each can be reported on its own.

## 3. Confirm or assume

**Default mode.** In that message, before editing code, write a short "Task as I understand it":
- without marks: what is wrong now (with the transcript time or frame that shows it), what it should do instead, and where in the code that is (files you found);
- with marks: one entry per mark you will do, **Mark n**: what to change (from the fix; for a mark without a fix, your reading and what it rests on, e.g. "no fix; the still and the speech at 0:15 say …"), where on screen (the element, or the text near the point or box on the still), and where in the code. Write it even when nothing is unclear: it is how the user checks you read their marks right before code changes.

Then ask about what is genuinely unclear *in the recording*: two plausible readings of what the user said, an expected value they didn't state, a screen or mark you can't map to code, a mark without a fix whose still and surroundings don't tell what to change. Ask only questions whose answer would change what you build, all at once, at most a few. Don't ask things you can find out by reading the code. If nothing is unclear, say so and go straight on; don't stop for a ritual confirmation, because the user already explained the task once by recording it.

**Lazy mode** (`lazy` in the arguments). The user chose not to be asked anything. Don't ask; take the most likely reading of each unclear point and keep going. Note each such choice as you make it (with its mark number, when there are marks), because the final report must list every assumption: an unstated expected value, which of two readings you picked, a guess about intent, anything the recording didn't settle, and your reading of each mark without a fix. Lazy mode removes questions, not care: the same reading of the code, the same fix of the cause, the same tests.

## 4. Implement

Make the change the recording asks for, in the project's own style, and nothing beyond it. With marks, make the change each chosen mark asks for, and don't touch marks that weren't chosen, even if you see what they ask. If the user said what the correct behaviour or text should be, match it exactly (wording, placement). Unrelated problems you notice go into the report, not into the diff.

If a mark can't be done (you can't find the UI in this project, it needs something outside the code), skip it, keep going with the others, and say why in the report.

## 5. Verify with unit tests

First find out how this project tests: look for a test script in package.json, a Makefile target, pytest/jest/vitest/bun/go/cargo/xcodebuild config, or an existing tests folder.

**The project has tests:**
1. Add or update a unit test that covers the behaviour from the recording, one per mark whose behaviour a test can see (for a bug: a test that would have failed before your fix: the input the user showed, the output they said is correct).
2. Run the relevant tests, and the whole suite if it's reasonably fast.
3. If something fails, fix it and run again. Don't claim success on tests you didn't run.

**The project has no tests:** don't invent a test framework or add dependencies on your own: that's a decision for the user. Keep your code change, then stop and write a recommendation: which framework fits this stack and why, the command to add it, where tests would live, and the first test you'd write (the behaviour from this recording). Say clearly that the change is not verified by tests.

A unit test often can't see a visual result (layout, colour, position). If the recording or a mark was about how something looks, say what the test covers and what still needs a look in the app.

## 6. Mark done (recording with marks only)

Call `mark_recording_done` once with the recording's `id` (from the `id <id>, recorded …` header line) and the numbers of the marks you **finished**: the change is made and the tests you ran pass. A visual-only mark with its code change in place counts as finished (say in the report that its look is unchecked); so does a mark whose change is in place in a project with no tests, since the report already says nothing is verified by tests. Never include a mark you skipped, couldn't do, or whose tests fail. If none is finished, don't call it. This is the only write to Recorder the skill makes; never call it with `done: false`.

## 7. Report

End with a short report in this shape:

```
## Done: <one-line task>
Task as understood: <what was wrong → what it does now>, from <recording title>
Mark <n>: done | not done: <why> | already done, skipped      (one line per mark; only for a recording with marks)
  <what changed, one line>
Changed: <files, one line each on what changed (and for which mark)>
Tests: <command> → <result> (<new/updated test names>)   | or: no tests in this project, see recommendation
Marked done in Recorder: <mark numbers> | none            (only for a recording with marks)
Assumptions: <lazy mode: every assumption, one per line, with its mark number when there are marks; default mode: answers you got, or "none">
Not checked: <e.g. how it looks in the browser; omit if nothing>
```
