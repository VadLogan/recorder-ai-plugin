---
type: regex
target:
  source: file
  path: meetings/2026-12-08-thanks-for-joining-can-you-share-2.html
pattern: "^(?![\\s\\S]*http)[\\s\\S]*id=\"data\"[\\s\\S]*$"
weight: 1
---

The page exists next to the report, has its data block and contains no http URL
