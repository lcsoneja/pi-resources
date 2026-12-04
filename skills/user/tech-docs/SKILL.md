---
name: tech-docs
description: Use when writing or updating READMEs, runbooks, API docs, architecture docs, or changelogs. Do NOT use for inline code comments or feature specs.
---

# Technical Documentation

1. MUST inspect source routes, config files, and `git log` directly before writing documentation; NEVER guess flags, endpoints, or behavior.
2. MUST use templates in `references/doc-templates.md` for READMEs, OpenAPI/Markdown API docs (`docs/api/`), runbooks, and changelogs.
3. MUST include working commands, concrete examples, and rollback/verification steps where applicable.
4. MUST link to canonical files instead of duplicating volatile config snippets.
5. NEVER include AI filler, inflated claims, or staged transition phrasing; keep prose direct and testable.
