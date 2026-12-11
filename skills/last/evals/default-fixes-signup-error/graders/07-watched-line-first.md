---
type: llm
focus: trace
weight: 1
---

The first reply after get_recording begins with one line of the form `🤖 Watched “<title>” (<m:ss>, <n> clicks) · read in <m:ss>, ~<n> tokens.` (or `no clicks`; the `, ~<n> tokens` part only when get_recording's output ends with `About <n> tokens in this result (estimate).`, and then with that number shortened, e.g. 8412 → ~8.4k), using the recording's title, length and click count. The `read in` time comes from two `date +%s` Bash calls, one before get_recording and one after understanding the task and before any question or code edit. The line appears only once in the run
