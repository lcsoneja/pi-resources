---
name: implementation-craft
description: Use when implementing approved code changes or refactoring modules in dependency order. Do NOT use for initial feature planning or bug triage.
---

# Implementation Craft

1. MUST build in dependency order: schemas and core domain logic first, adapters and UI second.
2. MUST edit one cohesive file or component per batch; keep functions small with early returns and nesting <= 3 levels.
3. NEVER leave `// TODO` stubs, placeholder logic, or omitted code when modifying existing files.
4. NEVER install new packages, swap the agreed stack, or alter unrelated modules without user approval.
5. MUST run tests or checks after each behavior-preserving refactoring step; NEVER mix features into pure refactoring diffs.
6. MUST prioritize tech debt using `references/tech-debt-matrix.md` before scheduling cleanup.
7. NEVER report code as fixed, working, or passing without running the build, typecheck, linter, or test command directly.
