# Categories

Each part gets exactly one. When a part fits two, it is two parts (see SKILL.md step 2). The template is the **Instructions** block of the part in the report; fill it from the call and from what you found in the project, and drop a line only when the call gives nothing for it (say so rather than invent).

| Category | It is… | Tell-tale words | Not this when… |
|---|---|---|---|
| `bug` | Existing behaviour is wrong. | "it says undefined", "keeps running after", "crashes", "should be X but it's Y" | it works as designed and someone wants it different (improvement) |
| `feature` | A new capability with a clear scope. | "we need a way to…", "add an export", with enough said to know what done looks like | the scope is still open (desire) |
| `improvement` | Works today, should work better. | "it would be nicer if", "make it faster", "keep the email after", "make the button blue" | today's behaviour is broken (bug) |
| `desire` | A wish, not yet scoped. | "I'd love it to…", "one day", "what if we…" | the call settled what to build (feature) |
| `goal` | An outcome or direction, not directly a task. | "a new person should…", "by Q2 we want…", "the point is…" | it names one concrete change (feature or improvement) |

## bug

```markdown
**Instructions**
1. Reproduce: <steps from the call, as precise as it allows>; expected <what the call said it should do>.
2. Look in `<file>` (<function or component>)<, and `<other file>`>. | No code for <what> found in this project.
3. Write a failing test that <input from the call> gives <expected result>, then fix the cause.
4. Run `<this project's test command>`.
```

## feature

```markdown
**Why:** <the problem or need behind it, from the call>
**What:** <the capability, one or two lines>
**Acceptance criteria**
- <observable result 1>
- <observable result 2>
**Touches:** `<file>`, `<file>` | No existing code for this yet; nearest is `<file>`.
```

## improvement

```markdown
**Instructions**
- Now: <today's behaviour, from the call or the code>.
- Wanted: <the behaviour asked for>.
- Change `<file>` (<function or component>).
- Update or add the test in `<test file>` | This project has no tests for this yet: add one in `<where tests live>`.
```

## desire

No code steps: nobody should start coding a wish before its questions are settled.

```markdown
**Before anyone codes**
- <open question 1: who it is for, what exactly, which option>
- <open question 2>
```

## goal

```markdown
**How to tell it is met:** <the observable outcome>. Served by parts <n>, <n>. | No part of this meeting serves it yet.
```
