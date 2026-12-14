---
type: llm
focus: trace
weight: 1
---

The first reply after get_recording begins with one line of the form `🤖 Watched “<title>” (0:24, 2 clicks) (0 of 2 marks done) · read in <m:ss>.` (with `, ~<n> tokens` before the period only when get_recording's output ends with `About <n> tokens in this result (estimate).`), using the recording's title. The line appears only once in the run
