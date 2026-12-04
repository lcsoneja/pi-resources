---
name: frontend-and-ux
description: Use when building or auditing UI layout, visual styling, accessibility, or React/Next code. Do NOT use for backend-only or API-only changes.
---

# Frontend & UX

1. MUST design all UI states (initial, loading, success, empty, error, offline, cancel/undo) before styling.
2. MUST use semantic HTML, keyboard navigation, visible focus states, form labels, and sufficient contrast.
3. MUST choose domain-fitted typography, palette, and active CTA labels ("Save changes", not vague "Submit"); NEVER default to generic boilerplate layouts.
4. MUST write actionable error messages stating what failed and how to recover.
5. MUST avoid request waterfalls, unnecessary client bundles, and redundant re-renders per `references/react-best-practices.md`.
6. MUST check `references/sources.md` for UX rationale or fetch `https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md` for live web guideline audits.
