# Pi wiring for EGM

How to run the Goldfish protocol with Pi subagents. The parent session is the Elephant; it keeps intent, arbitration, and final acceptance.

## Launching a fresh Goldfish

```typescript
subagent({ agent: "reviewer", task: "<self-contained brief from references/roles-and-protocol.md>" })
```

- Launches are async by default; native completion wakes the session, so do not sleep or poll.
- Context is fresh by default. Do **not** pass `context: "fork"` - forking the parent's history hands the reviewer the design conversation and voids the review.
- Keep the brief self-contained; the child starts cold.
- Children may not spawn children unless the user explicitly authorised nested delegation. The parent launches the whole swarm.

## Parallel independent reviews

```typescript
subagent({ workflow: "parallel", args: { tasks: [
  { agent: "scout",    task: "<Check A: comprehension brief>",        output: "reviews/<date>-A-comprehension.md" },
  { agent: "reviewer", task: "<Check B: edge cases and failure modes>", output: "reviews/<date>-B-edges.md" },
  { agent: "reviewer", task: "<Check B: dependencies and sequencing>",  output: "reviews/<date>-B-deps.md" },
  { agent: "reviewer", task: "<Check C: implementation readiness brief>", output: "reviews/<date>-C-readiness.md" }
] } })
```

Rules that keep this honest:

- One reviewer per concern. Three narrow reviews beat one broad one.
- Bind output to a file; a filename mentioned inside the task text does not route output.
- Never run two writers in one worktree. Reviewers are read-only.

## Scripted fanout (when later steps depend on earlier results)

```js workflow
const readiness = await runs.run("readiness", { label: "Check implementation readiness", agent: "reviewer", task: "..." });
const reviews = await runs.all([
  { key: "edges", label: "Attack edge cases", agent: "reviewer", task: "..." },
  { key: "deps",  label: "Attack dependencies", agent: "reviewer", task: "..." }
]);
return [readiness.output, ...reviews.map((review) => review.output)];
```

Use a script only when a later brief depends on an earlier result; otherwise the plain parallel form is simpler.

## Role and model routing

| Step | Role | Notes |
| --- | --- | --- |
| Comprehension | `scout` | Read-only reconnaissance; no shell, no edits |
| Adversarial review | `reviewer` | Fresh-context critique with a merge verdict |
| Readiness, claim verification | `reviewer` or `evidence-auditor` | `evidence-auditor` may run only parent-authorised, non-destructive commands |
| Hard arbitration | `oracle` / `delegate` | Advisory and read-only; the parent decides |

Pass each role's approved model explicitly when settings require it. If the approved route is unavailable, rejected, or resolves to something else, stop and report - do not substitute a different model silently.

## Artifacts

```text
docs/designs/<YYYY-MM-DD>-<slug>.md      the design document (source of truth)
reviews/<YYYY-MM-DD>-<check>-<area>.md   Goldfish reports, linked from the Review Log
```

Keep both in the repository so the design and its critique travel with the code.

## Degraded mode

If fresh subagent contexts are unavailable (no subagent capability, isolation broken, provider refused):

1. Stop the Goldfish phase - do not simulate it with the same session.
2. Mark the document `Status: self-reviewed (not independently verified)`.
3. State that limitation wherever the design is summarised or approved.
4. Offer the human the choice: wait for reviewers, or proceed with the risk recorded.

A design reviewed only by its author has not been reviewed. Saying so is part of the method, not a failure of it.
