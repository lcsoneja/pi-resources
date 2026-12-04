---
name: skill-lifecycle
description: Use when creating, refactoring, validating, or auditing Pi skills and session skill usage. Do NOT use for non-skill coding or documentation tasks.
---

# Skill Lifecycle

1. MUST place each skill at `<skill-name>/SKILL.md` with matching lowercase-hyphen `name` (`<= 64` chars).
2. MUST keep frontmatter `description` `<= 200` chars (Pi max 1024) stating both `Use when ...` and `Do NOT use for ...`.
3. MUST write imperative `MUST` / `NEVER` / numbered steps and offload checklists, templates, or examples to `references/` so `SKILL.md` stays `< 150` lines.
4. MUST consult `references/authoring-details.md` for full packaging and frontmatter edge cases.
5. MUST audit real skill usage with `python scripts/count_skill_usage.py --days 30 --top 20` (unit tests in `tests/`).
6. NEVER claim a skill works before checking name collisions across all skill roots, running `/reload`, and testing with a realistic prompt.
