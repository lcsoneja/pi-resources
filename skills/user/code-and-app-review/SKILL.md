---
name: code-and-app-review
description: Use when reviewing PR diffs, auditing app quality, or checking release readiness. Do NOT use for initial feature drafting or debugging.
---

# Code & App Review

1. MUST inspect actual diffs (`git diff main...HEAD --stat`) and changed files before reporting findings.
2. MUST execute all four review passes (Security, Correctness, Performance, Maintainability) and user-journey state checks per `references/review-checklist.md`.
3. MUST format each finding strictly as `[SEVERITY] file:line — Issue | Suggested fix: ...` (`CRITICAL`, `MAJOR`, `MINOR`, `SUGGESTION`).
4. MUST separate verified runtime/test evidence from static inspection.
5. NEVER certify tests, builds, or environments you did not personally execute and observe.
