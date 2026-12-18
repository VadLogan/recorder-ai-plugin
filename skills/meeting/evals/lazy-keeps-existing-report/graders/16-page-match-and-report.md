---
type: regex
target:
  source: file
  path: meetings/2026-12-08-thanks-for-joining-can-you-share-2.html
pattern: "^(?![\\s\\S]*\"matches\"\\s*:\\s*\"(?!BL-02\"))(?![\\s\\S]*\"BL-02\"[\\s\\S]*\"matches\"\\s*:\\s*\"BL-02\")[\\s\\S]*\"report\"\\s*:\\s*\"meetings/2026-12-08-thanks-for-joining-can-you-share-2\\.md\"[\\s\\S]*\"start\"\\s*:\\s*\"00:41\"(?:(?!\"category\")[\\s\\S])*\"matches\"\\s*:\\s*\"BL-02\""
weight: 1
---

The page's data names the Markdown report's path, and only the keep-email part (00:41) matches BL-02
