# Report layout

## File name

`meetings/<YYYY-MM-DD>-<slug>.md` in the project root.
- Date: the date part of `recorded <createdAt>` in the header.
- Slug: the meeting title in lowercase, letters and digits only (accents dropped), words joined by `-`, at most the first 6 words. `Weekly product sync` → `weekly-product-sync`; `Thanks for joining. Can you share the sign-up page?` → `thanks-for-joining-can-you-share`.
- If the `.md` or the `.html` with that name exists, never overwrite it: add `-2` (`…-weekly-product-sync-2.md`), then `-3`, and so on, to the first name free for both. The page always has the report's name with `.html`.

## Layout

Fill this exactly; values are an example. One section per part, in time order. Category is capitalized in headings (`Bug`, `Feature`, `Improvement`, `Desire`, `Goal`).

```markdown
# Weekly product sync

2026-12-11 · 52:10 · recording 01JF3Z8Q4M2V6T9K0B7X5C1D3E · Me, Others · 5 parts, 1 skipped

## Summary
- One bug in the HUD and one improvement to naming recordings, both ready for an agent.
- Meeting recording itself was asked for: proposed as a new feature.
- Codex support came up again: matches BL-07, not added twice.

## 1 · Bug · 02:05–04:40 · HUD timer keeps running after Stop
> "The HUD timer keeps running after I stop, it just counts on." · Others, 04:12

**Owner:** You · "I'll take the timer one." · Me, 04:35

**Instructions**
1. Reproduce: start a recording, press Stop in the HUD, watch the timer.
2. Look in `app/Sources/Capture/RecordingSession.swift` and the HUD view (feature 005).
3. Write a failing test that stopping the session stops the timer, then fix it.
4. Run `scripts/rebuild.sh test`.

**Hand-off:** `/bug` → features/005-recording-hud/bugs.md

## 2 · Improvement · 04:40–09:15 · Rename recordings from the Recordings window · matches BL-04
> "It would be great to rename recordings, the first sentence is usually 'okay so'." · Others, 06:02

**Owner:** Unassigned · Nobody took this on.

**Instructions**
- Now: the title is the first phrase cut to 60 characters (001).
- Wanted: rename in place in the Recordings window, saved to `manifest.json`, shown by `/recorder:list`.
- Update the title test in `PackageTests`.

**Hand-off:** tick BL-04, then `/feature new`

## 3 · Feature · 09:15–17:30 · Record whole meetings
> "Could it record the whole call, not just me?" · Others, 09:40

**Owner:** Others · "We'll write up what we need by Friday." · Others, 16:58

**Why:** decisions from calls get lost or retyped by hand.
**What:** a meeting mode that records both sides of a call.
**Acceptance criteria**
- Both voices end up in one transcript, told apart.
**Touches:** `app/Sources/Capture/`

**Hand-off:** `/feature new`

## 4 · Desire · 17:30–21:00 · Work with Codex too · matches BL-07
> "I'd love it to work with Codex one day." · Others, 18:20

**Owner:** Unassigned · Nobody took this on.

**Before anyone codes**
- Which agent first? Does it speak MCP, or does it need its own adapter?

**Hand-off:** add this meeting as a source on BL-07

## 5 · Goal · 21:00–24:10 · From recording to merged PR without asking anyone
> "A new person should get from a recording to a merged PR without asking anyone." · Me, 21:34

**Owner:** You · "That's what I'm aiming for this quarter." · Me, 22:10

**How to tell it is met:** a newcomer records a task and the agent's PR is merged with no question back. Served by parts 1 and 2.

**Hand-off:** backlog.md, Open decisions

## Skipped
- 00:00–02:05 · small talk before the agenda
```

## Rules

- Header line: date · length (`mm:ss`, or `h:mm:ss` from an hour) · `recording <id>` · speakers who talked (`Me, Others`) · `<n> parts, <k> skipped` (`, <k> skipped` left out when nothing was skipped).
- Summary: 3–5 lines on what came out of the call: what is ready for an agent, what needs a decision, what matched an existing item.
- Part heading: `## <n> · <Category> · <start>–<end> · <title>`, plus ` · matches <item>` when it duplicates an existing item.
- Under it, in this order: one or more quotes (`> "…" · <speaker>, <time>`), the **Owner:** line, the category's block from `categories.md`, the **Hand-off:** line.
- **Owner:** `You` or `Others` with the quote that shows who took it on (`· "<quote>" · <speaker>, <time>`); `Unassigned · Nobody took this on.`
- **Skipped**: one line per range, `- <start>–<end> · <what it was>`. If nothing was skipped, leave the section out.

## Preview page

The data `scripts/preview.sh` writes into the page: one JSON object, the report's content and nothing more. Text is plain text, never HTML (the page shows `<b>` as typed); `` `code` `` spans become code, as in the report.

```json
{
  "meeting": {"title": "Weekly product sync", "date": "2026-12-11", "length": "52:10",
              "speakers": "Me + Others", "shared": "window",
              "report": "meetings/2026-12-11-weekly-product-sync.md"},
  "summary": ["One bug in the HUD and one improvement to naming recordings, both ready for an agent."],
  "parts": [
    {"category": "bug", "start": "02:05", "end": "04:40", "title": "HUD timer keeps running after Stop",
     "matches": null,
     "quotes": [{"text": "The HUD timer keeps running after I stop, it just counts on.", "speaker": "Others", "time": "04:12"}],
     "owner": "you",
     "ownerQuote": {"text": "I'll take the timer one.", "speaker": "Me", "time": "04:35"},
     "blocks": [{"label": "Instructions", "ordered": true,
                 "items": ["Reproduce: start a recording, press Stop in the HUD, watch the timer.", "Run `scripts/rebuild.sh test`."]}],
     "handoff": "/bug"}
  ],
  "skipped": [{"start": "00:00", "end": "02:05", "what": "small talk before the agenda"}]
}
```

- `meeting`: `shared` is what the get_meeting header says was shared (`window`, `screen`, `area`, `audio only`); `report` is the `.md` path.
- `summary`: the report's summary lines.
- `parts`: one per report part, in the same order (the page numbers them from 1). `category` lowercase (`bug`, `feature`, `improvement`, `desire`, `goal`). `owner` is `you`, `others` or `unassigned`; `ownerQuote` only for `you` and `others`. `matches` is the item id (`BL-04`) or `null`.
- `blocks`: the category's block from `categories.md`, one entry per bold label: `{"label", "text"}` for a one-line label (**Why:**, **How to tell it is met:**), `{"label", "items", "ordered"}` for a list (**Instructions** numbered for a bug, bullets otherwise; **Acceptance criteria**; **Before anyone codes**).
- `handoff`: the report's **Hand-off:** text without backticks; the page's Copy button copies it.
- `skipped`: the report's skipped ranges (`[]` when none).
