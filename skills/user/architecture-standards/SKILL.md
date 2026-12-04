---
name: architecture-standards
description: Use when designing module boundaries, API contracts, data models, or local server apps. Do NOT use for approval-gated planning or UI styling.
---

# Architecture Standards

1. MUST separate domain logic from UI components, HTTP/CLI handlers, and database queries.
2. MUST name modules by domain capability (`OrderCalculator`, `SessionStore`); NEVER create generic dumping grounds (`utils`, `helpers`, `common`).
3. MUST prefer standard or maintained libraries over custom infrastructure unless domain constraints force custom code.
4. NEVER build speculative abstractions for a single caller; wait for the second concrete caller.
5. MUST define API contracts, storage choices, idempotency, timeouts, and error schemas before wiring clients.
6. MUST consult `references/architecture-checklist.md` for local server + dashboard builds and prototype safety guardrails.
7. MUST state explicit trade-offs and scale/revisit triggers for every architectural choice.
