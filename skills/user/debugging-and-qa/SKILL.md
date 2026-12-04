---
name: debugging-and-qa
description: Use when debugging errors, writing regression tests, or running Playwright/beta QA. Do NOT use for designing new features or database schemas.
---

# Debugging & QA

1. MUST read the full error trace, state, and data flow before editing code.
2. MUST state the root cause in 1–2 sentences before writing a fix.
3. MUST apply the minimal targeted fix; NEVER alter unrelated code.
4. MUST write or update a failing regression test first (Red -> Green -> Refactor) when a test harness exists, then re-run to verify pass.
5. MUST run `python scripts/with_server.py --help` first before writing Playwright browser checks; reuse patterns in `examples/`.
6. MUST consult `references/qa-checklists.md` for SEV1–SEV4 incident triage and exploratory beta-test paths.
7. NEVER invent defects or certify behavior on environments or devices that were not executed.
