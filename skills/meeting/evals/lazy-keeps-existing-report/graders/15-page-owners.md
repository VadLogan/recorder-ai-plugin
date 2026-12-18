---
type: regex
target:
  source: file
  path: meetings/2026-12-08-thanks-for-joining-can-you-share-2.html
pattern: "^(?![\\s\\S]*\"owner\"\\s*:\\s*\"others\")(?![\\s\\S]*\"owner\"\\s*:\\s*\"you\"[\\s\\S]*\"owner\"\\s*:\\s*\"you\")[\\s\\S]*\"category\"\\s*:\\s*\"improvement\"(?:(?!\"category\")[\\s\\S])*\"start\"\\s*:\\s*\"00:34\"(?:(?!\"category\")[\\s\\S])*\"owner\"\\s*:\\s*\"you\""
weight: 1
---

On the page only the blue-button part (00:34) is owned by you, and no part by others
