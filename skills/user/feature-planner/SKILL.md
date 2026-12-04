---
name: feature-planner
description: Use when building new features, designing databases, or planning multi-file changes. Do NOT use for single-file bug fixes or already-approved plans.
---

# Feature Planner

1. NEVER write application code before presenting a plan and receiving explicit user approval.
2. MUST inspect relevant existing code and schemas before drafting the plan.
3. MUST follow `references/plan-template.md` to output:
   - Testable acceptance criteria and explicit non-goals
   - Dependency-ordered modules (Schema/DB -> Logic -> API -> UI)
   - Input-Process-Output (IPO) mapping per module
   - At least 3 plausible failure modes and their handling
   - Ordered file sequence and smallest verification check per criterion
4. MUST ask 1–3 targeted questions when requirements are ambiguous; NEVER invent answers to material unknowns.
5. MUST stop after the plan and wait for user approval before coding.
6. MUST hand off high-risk migrations or contested architectures to `design-review-egm` before implementation.
