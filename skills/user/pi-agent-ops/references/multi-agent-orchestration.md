# Multi-Agent Orchestration — Software Delivery Fleet

Reference for the agency-style delivery fleet installed as user subagents. The parent session is the **project coordinator**: it owns scope, sequencing, arbitration, integration, and final acceptance. Children never accept their own work.

## Topology

```text
Coordinator  (parent session — scope, dispatch, arbitration, acceptance)
├── product-lead   [GLM-5.3 Flash]  Discovery     → scout, researcher, flash-recycler, designer
├── arch-lead      [GLM-5.3 Flash]  Architecture  → researcher, security, evidence-auditor, scout
├── build-lead     [GLM-5.3 Flash]  Implementation→ worker, integrator
└── verify-lead    [GLM-5.3 Flash]  Verification  → test-author, verifier, reviewer, evidence-auditor
```

Leads are depth-1 dispatchers: they fan out to leaves and never chain further. Leaves are depth-0 and cannot spawn agents. This keeps every hop visible to the coordinator and caps the coordination cost.

## Roster

| Agent | Lane | Model | Depth | Writes |
| --- | --- | --- | --- | --- |
| `product-lead` | Discovery | GLM-5.3 Flash (escalate to GPT-6 Luna) | 1 | `SPEC.md` only |
| `arch-lead` | Architecture | GLM-5.3 Flash (escalate to GPT-6 Luna) | 1 | `DECISIONS.md` only |
| `build-lead` | Implementation | GLM-5.3 Flash (escalate to GPT-6 Luna) | 1 | files in its worktree |
| `verify-lead` | Verification | GLM-5.3 Flash (escalate to GPT-6 Luna) | 1 | `EVIDENCE.md` only |
| `designer` | Design/UX | GPT-6 Luna | 0 | `DESIGN.md` only |
| `security` | Security | GPT-6 Luna | 0 | `SECURITY.md` only |
| `integrator` | Implementation | GPT-6 Luna | 0 | its assigned seam + wiring |
| `release` | Delivery | GPT-6 Luna | 0 | build/CI/runbook files |
| `test-author` | Verification | DeepSeek V4.1 Flash | 0 | test files |
| `verifier` | Verification | DeepSeek V4.1 Flash | 0 | evidence artifact |
| `worker` *(builtin)* | Implementation | GPT-6 Luna | 0 | assigned slice |
| `reviewer` *(builtin)* | Verification | GPT-6 Luna | 0 | nothing (read-only) |
| `evidence-auditor` *(builtin)* | Verification | GPT-6 Luna | 0 | nothing (read-only) |
| `oracle` *(builtin)* | Escalation | GPT-6 Luna | 0 | nothing (read-only) |
| `researcher` *(builtin)* | Any | GPT-6 Luna | 0 | brief only |
| `scout` | Any | GPT-6 Luna | 0 | handoff only |
| `flash-recycler` | Any | DeepSeek V4 Flash | 0 | handoff only |
| `documentator` | Docs | GPT-6 Luna | 0 | assigned docs |

Model policy: **GPT-6 Luna** for judgement roles, **DeepSeek V4.1 Flash** for high-volume mechanical roles (test authoring, execution, retrieval), **GLM-5.3 Flash** for lane leads. No other route is permitted; `subagents.modelScope` is `enforce: true, strict: true`, so an agent without an allowlist entry cannot launch.

## Coordinator protocol

1. **Intake** — restate the request as testable acceptance criteria and an explicit out-of-scope list. No delegation before this exists.
2. **Dispatch** — one lead per lane, cold-start complete packet: goal, target/cwd/ref, authority, evidence, success criteria, validation, output, stop rules.
3. **Sequence** — discovery → architecture → build → verify. Run independent lanes concurrently; serialize anything touching the same files.
4. **Integrate** — the coordinator owns the merge seam and the combined build, not the leads.
5. **Accept** — inspect the changed files and re-run the deciding check. `implemented` ≠ `accepted`. A lead's verdict is a claim, not proof.
6. **Report** — what was inspected, executed, and verified; what remains untested; blockers.

## Handoff artifacts

Artifacts, not chat history, carry intent between lanes — this is the documented fix for the planner-to-coder information loss that dominates multi-agent code-generation failures.

| Artifact | Owner | Contains |
| --- | --- | --- |
| `SPEC.md` | product-lead | acceptance criteria, out-of-scope, assumptions, constraints, open questions |
| `DECISIONS.md` | arch-lead | components, interfaces, data model, failure strategy, NFRs, rejected alternatives, decision ledger |
| `DESIGN.md` | designer | journeys, states, tokens, accessibility criteria, implementation constraints |
| `SECURITY.md` | security | ranked findings with location, effect, evidence, remediation, verification check |
| `EVIDENCE.md` | verify-lead / verifier | per check: criterion, command, cwd, exit status, deciding output, state |
| `PLAN.md` | coordinator | task graph, owners, dependencies, status |

## Capacity and ownership rules

- Self-imposed **3 concurrent children**; the runtime allows more (10 async runs per session, 64-call fan-out budget). More agents is not more quality — collaborative scaling saturates, and debate-heavy fanouts do not reliably beat a single strong agent at equal compute.
- **One writer per worktree at a time.** `build-lead` serializes writers inside a worktree; parallel writers require separate worktrees created by the coordinator.
- Leaves never edit outside their assigned seam; a needed change elsewhere is reported upward, not made.
- `test-author`, `verifier`, `reviewer`, and `evidence-auditor` must not modify production code. `verifier` executes checks designed by others and reports only what it observed.

## Verification gates

1. Does a runnable check exist for every acceptance criterion? (test-author)
2. Has it been executed on the exact revision under test? (verifier)
3. Did an independent reader find defects the author missed? (reviewer, distinct angles)
4. Is any load-bearing claim unsupported by its evidence? (evidence-auditor)
5. Did the coordinator re-run the deciding check before accepting? (coordinator)

## Escalation

- Lead verdicts uncertain or lanes disagreeing on facts → `oracle` (read-only critique), not a vote.
- Contested material decisions with real trade-offs → `council-mode` with read-only advisors.
- Drift between the original request and the delivered artifact → coordinator re-reads `SPEC.md` and rejects.

## Anti-patterns

- Spawning a lead for a single-file change; launching a reviewer with no diff to review.
- Three reviewers with identical angles, or resolving disagreement by majority.
- Leaves inventing interfaces because the architecture artifact was missing.
- Reporting "tests pass" from a child that never ran them.
- Letting a lead accept its own lane's output.

## Environment constraints (verified 2026-10-23)

Measured on this machine, not assumed:

| Path | Result |
| --- | --- |
| Foreground child (`async: false`) | **Works.** Native tools available: read, grep, find, ls, bash, edit, write. `product-lead` wrote a real `SPEC.md`; `verifier` ran `bash` (exit 0, output `42`) and wrote `EVIDENCE.md`. |
| Detached child (async, the extension default) | **Broken.** The child's only callable tool is `fabric_exec`, whose handler is not loaded in the detached runner: every call returns `Tool fabric_exec not found`. Reproduced on both GLM-5.3 Flash and DeepSeek V4.1 Flash. |
| Nested fanout from a foreground lead | **Aborts.** `allowNestedSubagents: true` + `allowedAgents` are declared on all four leads, but a nested launch from a foreground child fails with `This operation was aborted` (reproduced twice: verifier leaf, scout leaf). |

Consequences for operating the fleet:

1. **Run lanes foreground.** `asyncByDefault` is set to `false` in `~/.pi/agent/extensions/subagent/config.json` (backup: `config.json.bak-20261023-async-default`). Do not flip it back until detached children can call tools.
2. **Topology is a flat star for now.** The coordinator composes a lane as a chain (discovery → architecture → build → verify) and does the fanout itself. Lead-owned fanout stays declared but unused until nesting works.
3. `excludeTools: fabric_exec` is declared on every fleet agent so the dead tool cannot tempt a model into a retry loop.
4. Lane verdicts are still evidence-bound: the coordinator re-runs the deciding check before accepting.

Escalation path if nesting must work: make the code-mode tool path available to detached children (for example by loading the fabric extension in child sessions), or run parallel lanes as foreground lanes inside one workflow script. Neither is enabled yet.

## Setup and checks

- Agent files: `~/.pi/agent/agents/*.md` (frontmatter: name, model, tools, depth, acceptance role).
- Model allowlists: `~/.pi/agent/settings.json` → `subagents.modelScope.agents.<name>.allow`.
- Inspect: `subagent({ action: "list" })` (executable vs restricted), `subagent({ action: "models" })` (effective route per agent), `/subagents-fleet` (live runs), `/subagent-cost` (spend).
