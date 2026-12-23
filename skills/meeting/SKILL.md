---
name: meeting
description: Turn a Recorder AI meeting (a whole call recorded on the user's Mac, with a Me / Others transcript and key frames of what was shared) into a triaged Markdown report. Loads the latest meeting, or the one whose id is given, through the recorder MCP server's get_meeting tool, splits it into parts at topic changes, labels each part bug, feature, improvement, desire or goal, gives each an owner (You, Others or Unassigned) backed by a quote, checks the project's backlog and bug lists for duplicates, writes instructions an agent can act on to meetings/<date>-<slug>.md, writes the same report as a self-contained HTML page next to it and opens it, then asks which parts to start. Use whenever the user types /recorder:meeting, says "triage my meeting", "what came out of the call", "turn the sync into tasks", "go through the meeting I recorded", or otherwise points at a recorded call or meeting as the source of work, even without naming the skill. Pass "lazy" to write the report without questions.
argument-hint: "[last | meeting-id] [lazy]"
---

# Triage a meeting

The user recorded a call with Recorder. The microphone is **Me** (the user), the system audio is **Others** (everyone else on the call). Bugs, feature requests and ideas were agreed out loud and would otherwise be lost or retyped. Your job is to turn the call into a report the user can act on: one part per topic, each with a category, an owner, the words that back it, and instructions shaped so an agent could pick it up cold.

The report is the deliverable. Changing code is not part of this skill until the user picks an item afterwards, because a meeting is a list of candidates, not a set of decisions to carry out.

Arguments: `$ARGUMENTS`
- A 26-character id (ULID, e.g. `01JEMX7Q2B4C6D8E9F0G1H2J3K`) → that meeting. No id, or `last` → the latest.
- The word `lazy` → lazy mode (step 6). Anything else is extra context from the user (for example who "Others" are, or what the call was about).

## 1. Load the meeting

Call `get_meeting` from the `recorder` MCP server (full name like `mcp__plugin_recorder_recorder__get_meeting`, or `mcp__recorder__get_meeting` when the server was added by hand), with `id` if one was given. If the user asks which meetings they have, or describes an older one ("yesterday's sync"), call `list_meetings` first and pick the one that matches; ask only if several match.

- **"no meetings yet"** → tell the user to record one with Recorder (Meeting in the capture bar) and stop.
- **Tool missing or the server fails to start** → tell the user the plugin can't reach Recorder: install Recorder.app in /Applications, or set `RECORDER_MCP` to the server binary, then restart Claude Code. Stop.
- **Any other tool error** (not a meeting id, a recording's or a guide's id, still processing, the newest one is being made secure, "update Recorder") → pass it on as is and stop.

The result opens with a header (`🤖 Recorder meeting · “<title>”`, then `<h:mm:ss> · <shared> · Me + Others… `, then `id <id>, recorded <createdAt>`), a line on who Me and Others are, the transcript as `[<m:ss>] Me: …` / `[<m:ss>] Others: …`, and up to 20 key frames of what was shared. Don't re-dump it; the user was in the call.

A header line `Hidden on purpose: …` means the user removed secrets or personal data from the meeting: areas in the frames are blurred or covered, and placeholders such as `[phone]` or `[api key]` stand where the words were. Keep placeholders as they are in quotes. Don't guess the value, don't ask for it, and don't make a part or an unclear point out of it.

## 2. Split into parts

Read the whole transcript before cutting anything. A part is one topic: it starts where the talk turns to something new and ends where the next one starts. Give each part a time range (from its first line to the start of the next part), a one-line title in plain words, and the speakers who talked in it. Together, parts and skipped ranges cover the whole call: the first range starts at 00:00 and the last ends at the meeting's length.

- **Skipped**: small talk, greetings, "can you see my screen", scheduling the next call. List each such stretch with its time range and a few words on what it was, so the user can see nothing was dropped silently.
- **Mixed topics**: a part that holds two kinds of thing (a bug and a wish raised in one breath) becomes two parts. They may share a time range; each gets its own quotes.
- **Key frames** show what was on screen during the part: read labels, error text, URLs and file names on them. They are good search terms for step 4.

Speech recognition makes mistakes, especially with names and code identifiers; check odd words against the frames. If a word from the transcript drives a decision and you can't tell what it was, that's an unclear point (step 6).

## 3. Categorize, quote, assign

Read `references/categories.md` for the five categories, how to tell them apart and the instruction template each one gets. Every part gets exactly one category.

**Evidence.** Every part quotes at least one line, word for word from the transcript, with speaker and time: `"…" · Others, 04:12`. Speakers are only ever **Me** and **Others** (or the label the transcript uses, such as `?`). Never put a name on a speaker, even if one is said in the call: the transcript can't tell who said what within Others, and a wrong name in a report sent around a team does harm.

**Owner.** Every part has exactly one owner, decided only by who *took it on*, never by who raised it:
- **You**: Me took it on ("I'll take the timer one"), or agreed when asked ("Can you do the export?" … "Sure").
- **Others**: someone on the other side took it on.
- **Unassigned**: nobody did. "Good idea", "Right, I see it" and "I'll note it" acknowledge an item; they don't take it on.

Back You and Others with the quote that shows it, with speaker and time. Unassigned reads "Nobody took this on."

**Times** in the report are `mm:ss` (zero-padded, as `04:12`), or `h:mm:ss` from an hour on; convert from the transcript's `[m:ss]`.

## 4. Look in the project

The instructions are only useful if they point at this project's real code and lists, so look them up rather than guess.

**Code.** For each part, search the project for what the call named: on-screen text from the frames, labels, error messages, screen and component names, file names. Read enough to name the files (and functions) the work would touch, and how this project runs its tests. When nothing matches, the instructions say so plainly ("No code for the export screen found in this project"); an invented path sends an agent the wrong way.

**Duplicates.** Look for the project's own lists of work: `backlog.md`, `bugs.md` (also under `features/*/` and `bugs/`), `TODO.md`, `ROADMAP.md`, or whatever its `CLAUDE.md` or README names. For each part, check whether an item there already says the same thing (same problem or wish, even in other words). If so, mark the part `matches <item>`: the item's id if it has one (`BL-04`, `B-012`), else the file and line (`TODO.md:14`). A matching part stays in the report, because the call may add evidence, but its hand-off updates the existing item instead of filing a new one. No lists in the project → skip this, and say so in the summary only if it matters.

**Hand-off.** Work out what this project uses to file or start work: its commands (`.claude/commands/`, skills, or commands its `CLAUDE.md` names, such as `/bug` or `/feature new`), and its lists (a backlog line). Suggest those per part. When the project has none, the hand-off is to work on the item in this session, following its instructions.

## 5. Write the report

Read `references/report.md` for the exact layout and the file name rule, and write the report to `meetings/<YYYY-MM-DD>-<slug>.md` in the project (create `meetings/`; never overwrite an existing file). Parts are in time order and numbered from 1.

**Preview page.** Then write the same report as a page the user can scan, jump around and find their own items in: `meetings/<YYYY-MM-DD>-<slug>.html`, the same name as the `.md`. Build the data described under "Preview page" in `references/report.md` (data only: the page's look and script are fixed in `references/preview.html`) and pipe it to the script in this skill's folder, which copies the template, writes the data into it with every `<` written as `\u003c` (so meeting text can't close its script block), and refuses to overwrite:

```bash
sh <this skill's folder>/scripts/preview.sh meetings/<YYYY-MM-DD>-<slug>.html <<'JSON'
{"meeting": {…}, "summary": […], "parts": […], "skipped": […]}
JSON
```

Default mode: then `open meetings/<…>.html` (macOS) so it shows in the browser. Lazy mode: don't open it, only print its path. If the script fails, say so in one line and carry on: the Markdown report is the deliverable.

Then send the user a message that opens with one line, once per task:

`🤖 Opened meeting “<title>” (<length>, <n> parts).`

e.g. `🤖 Opened meeting “Weekly product sync” (52:10, 5 parts).` Title from the header; length from the header's `h:mm:ss` without a zero hour (`0:52:10` → `52:10`, `0:01:02` → `1:02`); `<n>` is the number of parts, skipped ranges not counted. Then the paths of the report and of the page, and one line per part: `<n> · <Category> · <title> · <owner>` (plus `· matches <item>` when it does).

## 6. Hand off, or stop (lazy)

**Default mode.** Ask which parts to start, naming the suggested hand-off for each (`1 → /bug`, `3 → /feature new`, `2 → tick BL-04`), and that you can also work on one here, following its instructions. If anything was genuinely unclear in the call (a word you couldn't make out that changes an item, two plausible readings, whether a part is one topic or two), ask that in the same message, at most a few questions, and update the report after the answers. Don't change any code until the user picks an item; then do that item the way its instructions say (for a bug: failing test first, then the fix).

**Lazy mode** (`lazy` in the arguments). The user chose not to be asked anything. Ask nothing, start nothing, change no code: write the report, send the message from step 5, and end with **Assumptions**, one per line, every choice the call didn't settle: a category picked between two, where a part was cut, an owner read from a vague "sure", a misheard word you read one way, a duplicate match you judged by meaning. If there were none, say "Assumptions: none".
