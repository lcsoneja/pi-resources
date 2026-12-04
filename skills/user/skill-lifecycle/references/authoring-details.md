---
name: skill-authoring
description: Create, structure, validate, and improve Pi skills (SKILL.md directories). Use when the user asks to create a skill, turn a workflow into a skill, capture a repeated process as a reusable capability, write or fix SKILL.md frontmatter or descriptions, decide where a skill should live (user, project, or package), make a skill trigger more reliably, or review an existing skill for quality. Also use when a skill fails to load, collides with another skill name, or never triggers when it should.
---

# Skill Authoring (Pi)

A Pi skill is a directory containing `SKILL.md`: YAML frontmatter plus instructions. Pi advertises every skill by name and description, and loads the full instructions only when a task matches. Nothing executes on load, so a skill is the right tool when a workflow needs **more context** than a prompt template, but no new executable integration point.

This skill covers authoring. For the heavyweight Anthropic workflow (subagent eval runs, benchmark viewer, description-optimisation loop, packaging), read `../anthropic-skills/skills/skill-creator/SKILL.md` and its `scripts/`, `agents/`, and `references/` directories; use it after the draft here is working.

## Capability check first

Before writing anything, answer three questions out loud:

1. **Is a skill the right shape?** Needs context and guidance -> skill. Needs deterministic code execution -> script or extension. Needs a fixed reusable prompt the human types -> prompt template. Needs to run on every message -> extension.
2. **What exact user words should trigger it?** If you cannot write down realistic trigger phrases, the skill will not fire. The description is the routing mechanism, not documentation.
3. **What must be true when the skill finishes?** One observable acceptance condition. A skill with no success condition cannot be improved later.

## Anatomy and limits

```text
skill-name/
  SKILL.md            required: frontmatter + instructions
  references/         optional: detail loaded only when needed
  scripts/            optional: deterministic helpers
  assets/             optional: templates, icons, fixtures
```

Frontmatter fields (Agent Skills specification):

| Field | Purpose |
| --- | --- |
| `name` | Command and display name. Lowercase letters, digits, hyphens; no leading, trailing, or doubled hyphens; max 64 chars |
| `description` | Routing text shown to the model. Max 1024 chars; state **what it does** and **when to use it** |
| `license`, `compatibility`, `metadata` | Optional; use for bundled licences and environment requirements |
| `allowed-tools` | Experimental pre-approved tool list; omit unless required |
| `disable-model-invocation` | `true` makes the skill explicit-only (`/skill:name`) |

Rules that cause real failures:

- A missing or malformed `SKILL.md`, or a declared skill without a description, is **not loaded**.
- Name collisions keep the first discovered skill and warn. Check the target library before choosing a name.
- Match the directory name to `name` for portability, even though Pi itself tolerates a mismatch.
- Keep `SKILL.md` under roughly 500 lines. Push detail into `references/` and point to it from the body; a skill that loads everything up front defeats progressive disclosure.
- Refer to bundled files by **relative** path from the skill directory, and say that paths resolve relative to the skill directory. Never hardcode machine-specific absolute paths in a reusable skill.

## Writing the description

The description decides whether the skill is ever used. Cover the vocabulary a real user would type: synonyms, acronyms, casual phrasing, and the situations where the skill should win over an obvious alternative. Include negative boundaries when a neighbouring skill could be confused with it.

| Weak | Why |
| --- | --- |
| `Helps with PDFs` | No routing information |
| `Format data` | Nothing distinguishes it from a thousand other tasks |

| Strong | Why |
| --- | --- |
| `Extract text and tables from PDF files. Use when reading, converting, or inspecting PDFs, filling forms, or when a .pdf path is mentioned - not for spreadsheets or Word documents.` | States the action, the triggers, and the boundary |

Check the use case, not the topic: skills fire on tasks, not on nouns. "The user mentioned the word elephant" is not a trigger; "the user needs a design reviewed before implementation" is.

## The authoring loop

1. **Capture intent** from the conversation first. If the user said "turn this into a skill", the workflow already exists - extract the steps, tools, corrections, and output format from what just happened rather than inventing a new process. Confirm the gaps with the user before writing.
2. **Draft** `SKILL.md`: frontmatter, a two-line orientation, then imperative instructions. Prefer explaining *why* each rule matters over stacking capitalised MUSTs - a model that understands the reason generalises to cases you did not enumerate.
3. **Validate** (see below).
4. **Test with realistic prompts**, not abstract ones. Write two or three things a real user would type, run them, and watch whether the skill triggers and whether the output satisfies the acceptance condition.
5. **Improve** by generalising: remove instructions that did not change behaviour, add the ones whose absence caused the failure, and promote repeated work into `scripts/`.

## Validation checklist

Run this before telling the user the skill is done:

- `SKILL.md` exists, frontmatter starts on line 1, and `name` + `description` are present and within limits.
- `name` matches the directory and is unique across every loaded skill library. Search the user and project libraries, plus installed packages, for the same `name:` value.
- The description contains both what it does and when to use it, with realistic trigger phrases.
- Every relative path referenced in the body exists.
- Bundled scripts run from a clean shell (`--help` is enough) and declare required runtime dependencies.
- `/reload` in Pi, then check startup diagnostics for load warnings or collisions; confirm the skill appears as `/skill:<name>`.
- Run one realistic task end to end and inspect the actual output - not just the loaded instructions.
- State clearly what was verified and what was not (for example: "loads clean; task run not executed").

## Where the skill lives

| Location | Scope | Use for |
| --- | --- | --- |
| `~/.pi/agent/skills/<name>/SKILL.md` | Every working directory | Personal, reusable capability |
| `<project>/.pi/skills/<name>/SKILL.md` | One project (needs project trust) | Project conventions and workflows |
| `~/.agents/skills/`, `<project>/.agents/skills/` | Agent Skills standard locations | Cross-tool portability |
| Declared under `skills` in `settings.json` | Configurable | Non-standard locations, globs, exclusions |
| Pi package (`pi: { skills: [...] }`) | Distributable | Sharing several resources as one unit |

Choose the narrowest scope that still works. A personal one-off belongs in the user library; anything a teammate needs belongs in the project or a package.

## Optional rigour for high-value skills

The full evaluation workflow - with-skill versus baseline runs, assertions, benchmark aggregation, an HTML review viewer, and a description-optimisation loop - lives in the Anthropic `skill-creator` skill at `../anthropic-skills/skills/skill-creator/`. Use it when a skill will be used often, or when "is the new version actually better?" needs an evidence-backed answer rather than an opinion. It assumes Claude Code in places; adapt the prompts to Pi subagents and skip the packaging steps if the skill is personal.

## Anti-patterns

| Anti-pattern | Consequence |
| --- | --- |
| Duplicating an existing skill under a new name | Collision warnings, contradictory instructions, drift between copies - check the library first |
| Writing the skill as a novel | It loads half of it anyway and drowns the actual instructions |
| Burying triggers in the body rather than the description | The skill never fires; "when to use" info belongs in frontmatter |
| Hardcoded absolute paths, personal credentials, or machine names | Breaks for every other user and every other machine |
| Instructions the author never tested | The skill looks complete and silently fails in use |
| Claiming verification that did not happen | The next agent trusts a broken skill |
| Reusing a name already used elsewhere (for example the bundled Anthropic `skill-creator`) | First-loaded-wins collision; your version may silently not load |
