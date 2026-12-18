---
type: regex
target:
  source: file
  path: meetings/2026-12-08-thanks-for-joining-can-you-share-2.html
pattern: "^(?!(?:[\\s\\S]*\"category\"){4})[\\s\\S]*\"category\"\\s*:\\s*\"bug\"(?:(?!\"category\")[\\s\\S])*\"start\"\\s*:\\s*\"00:11\"[\\s\\S]*\"category\"\\s*:\\s*\"improvement\"(?:(?!\"category\")[\\s\\S])*\"start\"\\s*:\\s*\"00:34\"[\\s\\S]*\"category\"\\s*:\\s*\"improvement\"(?:(?!\"category\")[\\s\\S])*\"start\"\\s*:\\s*\"00:41\""
weight: 1
---

The page's data has exactly three parts, in order: a bug from 00:11, an improvement from 00:34, an improvement from 00:41 (so its counts are 1 bug, 2 improvements, as in the report)
