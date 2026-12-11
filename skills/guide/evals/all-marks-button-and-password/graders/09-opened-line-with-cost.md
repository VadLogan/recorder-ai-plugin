---
type: llm
focus: trace
weight: 1
---

The first reply after get_guide begins with one line of the form `🤖 Opened guide “<title>” (<done> of <N> done) · read in <m:ss>, ~<n> tokens.`, using the guide's title and progress. The `read in` time comes from two `date +%s` Bash calls, one before get_guide and one after understanding the marks and before any question or code edit. The `, ~<n> tokens` part appears only when get_guide's text block ends with `About <n> tokens in this result (estimate).`, and then shows that number shortened (e.g. 5120 → ~5.1k). The line appears only once in the run.
