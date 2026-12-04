---
name: dev-router
description: Use when onboarding into an unfamiliar repo or selecting the right SDLC skill. Do NOT use for trivial one-line edits or direct lookups.
---

# Dev Router

1. MUST read `AGENTS.md`, `CLAUDE.md`, `.pi/settings.json`, and `README.md` before editing an unfamiliar repo.
2. MUST inspect build, test, and lint configs (`package.json`, `pyproject.toml`, `tsconfig.json`, `Makefile`).
3. MUST load `references/onboarding-checklist.md` for deep codebase audits.
4. MUST load at most one primary SDLC skill per phase (two only across distinct layers like backend + UI).
5. NEVER invoke multiple overlapping skills in the same phase.

## Phase Routing

1. New feature, DB schema, or multi-file plan -> `feature-planner`
2. Formal design-doc red-team review -> `design-review-egm`
3. Module boundaries, APIs, or local server design -> `architecture-standards`
4. Code implementation or refactoring -> `implementation-craft`
5. Errors, test suites, or Playwright/beta QA -> `debugging-and-qa`
6. UI/UX, accessibility, or React/Next work -> `frontend-and-ux`
7. PR diff review or release-readiness check -> `code-and-app-review`
8. READMEs, API specs, runbooks, or changelogs -> `tech-docs`
9. External web lookup or cited research -> `web-research`
10. Subagents, MCP servers, LLM SDKs, or prompts -> `pi-agent-ops`
11. Creating, auditing, or refactoring Pi skills -> `skill-lifecycle`
