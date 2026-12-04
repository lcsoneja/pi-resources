---
description: Generate a conventional commit message from staged changes
argument-hint: "[type]"
---
Generate a commit message for the staged changes using conventional commits format.

Type: ${1:-feat}
Format: <type>(<scope>): <description>

Types:
- feat: A new feature
- fix: A bug fix
- docs: Documentation changes
- style: Code style changes (formatting, etc.)
- refactor: Code refactoring
- test: Adding or fixing tests
- chore: Maintenance tasks
- perf: Performance improvements
- security: Security fixes

Include:
- Short description (50 chars or less)
- Detailed body explaining what and why
- Footer with breaking changes or issue references if applicable