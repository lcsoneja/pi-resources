---
name: design-review-egm
description: Use when running an EGM design review with fresh zero-context reviewers on major specs. Do NOT use for small fixes or routine edits.
---

# Design Review (EGM)

1. NEVER edit production code while acting as the Elephant design session.
2. MUST verify repo layout, constraints, and open questions before drafting.
3. MUST scaffold `docs/designs/<YYYY-MM-DD>-<slug>.md` with `python scripts/scaffold_design.py` using `references/design-document-template.md`.
4. MUST iterate section-by-section (Problem, Technical Plan, Alternatives, Detailed Implementation) and state every assumption explicitly.
5. MUST launch independent fresh-context subagents (NEVER fork chat history) per `references/pi-wiring.md` and `references/roles-and-protocol.md`:
   - `scout`: comprehension check (document only)
   - `reviewer`: adversarial edge-case review (document + named files)
   - `reviewer` or `evidence-auditor`: implementation-readiness check (document + repo)
6. MUST record and resolve every finding (accept + edit, reject + reason, or defer + owner) and obtain human approval before coding.
7. MUST disclose when fresh-context isolation was unavailable; NEVER present self-review as independent review.
8. MUST run `python scripts/drift_check.py docs/designs/<file>.md` after implementation changes.
