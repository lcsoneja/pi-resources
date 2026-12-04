# Goldfish Protocol - briefs, criteria, recording

Read this before launching reviewers. The whole value of EGM is that a reviewer with **no shared context** can only use what the document says; every rule below protects that property.

## Non-negotiable properties of a Goldfish

1. **Fresh context.** The reviewer must never see the design conversation. Do not fork the parent chat, do not paste the transcript, do not summarise the discussion "for context". The document and its referenced files are the entire input.
2. **Read-only.** Goldfish report findings; they do not edit code, rewrite the design, or open pull requests.
3. **Independent instances.** Each check runs in its own session. A reviewer that already performed the comprehension check is no longer zero-context for the adversarial check.
4. **Findings, not verdicts.** A Goldfish may recommend, but the human decides what to accept.
5. **Declared limits.** Every report states what it read, what it could not verify, and what it assumed.

## Brief template

Every brief must be self-contained. If a reviewer would need the chat to understand the brief, the brief is broken.

```text
Goal: <one check - comprehension | adversarial review | implementation readiness>
Target: <absolute path to the design document>; repo: <absolute path>; ref: <branch/commit>
Type: <new feature | refactor | migration | architecture decision>
Inputs: Read the design document at <path>. Read only the source files it references, plus the minimum
  surrounding code needed to judge them. Do not read any other session history - there is none for you.
Task: <the specific check, copied from the matching section below>
Evidence: For every finding, cite the document section and the file/line it contradicts, or state that the
  document is silent on the point.
Required output: <verdict line> + findings as: [severity] claim - evidence - why it matters - suggested resolution
  + a short "limits" section.
Success: The parent can act on every finding without asking you a follow-up question.
Stop/escalate: If the document or a referenced file is missing, stop and report it rather than guessing.
```

Bind the report to a file rather than only returning prose, e.g. `output: "reviews/<date>-<concern>.md"`, so the review log in the design document can link it.

## Check A - Comprehension (document only)

Brief task text:

```text
Read the design document. Do not open any other file yet.
1. Restate the problem in your own words, in three sentences or fewer.
2. Restate the technical plan, naming each component and its responsibility.
3. List every decision that the document leaves to the implementer.
4. Name every term, file, or system the document uses without defining it.
```

Pass criterion: the restatement matches the author's intent and no decision is left implicit. Any term the document never defines is an ambiguity finding, not a vocabulary test.

This check is the cheapest and most discriminating one: if a zero-context reader cannot summarise the plan, imagine what an implementer will do with it.

## Check B - Adversarial review (document + referenced files)

Brief task text:

```text
Act as a sceptical senior engineer who did not attend the design discussion and has no stake in it.
Assume the design is wrong in at least three ways and find them. Then judge honestly; do not manufacture findings.
Look specifically for: unstated assumptions; edge cases and failure modes the plan ignores; hidden dependencies and
ordering constraints; security, privacy, and data-loss risks; operability (config, logs, rollback, migrations);
cost and performance cliffs; work that the plan quietly makes someone else's problem.
Rank findings by severity. State clearly if you conclude the design is sound, and say what would falsify that view.
```

Pass criterion: findings are concrete and falsifiable, each tied to a document section and evidence in the tree. "Consider adding more tests" is not a finding; "the plan migrates rows before backfilling `status`, so a failed run leaves rows unreadable - see `src/store/migrate.ts:41`" is.

Run this as several narrow reviewers rather than one general one when the surface is large - edge cases, dependencies, security, operability - because narrow briefs produce sharper findings.

## Check C - Implementation readiness (document + repository)

Brief task text:

```text
Read the design document, then inspect the repository at the given ref.
Decide whether a competent engineer could implement this plan without inventing decisions.
Verify that every file, module, and API the document names actually exists or is explicitly to be created.
List: (1) blocking gaps, (2) unanswered questions, (3) contradictions between the document and the current code,
(4) sequencing or ownership ambiguity, (5) anything the document claims about existing behaviour that the code contradicts.
Quote the contradicting code for every claim in (5).
```

Pass criterion: no blocking gaps, no contradictions, and the file/order list is complete enough to execute. Claims about existing behaviour must be verified against the code, not accepted from the document.

## Recording findings

Append to the design document's **Review Log** table:

| Date | Check | Reviewer | Verdict | Findings | Resolution |
| --- | --- | --- | --- | --- | --- |

For each finding record: severity, the claim, its evidence, the decision (accepted / rejected / deferred), the reason, and the document section edited. Rejected findings still get their reason recorded - that is what stops the same argument next week.

## Escalation and adjudication

- Reviewers disagree: the parent (Elephant) arbitrates; use `oracle` or `delegate` as advisory readers when a decision is genuinely hard, and record the reasoning.
- A finding threatens scope or budget: escalate to the human, do not silently absorb it.
- A finding is about *how well* the code is written rather than *what* is designed: route it to normal code review instead.
- The document keeps failing the same check: the Problem or Technical Plan section is probably wrong. Rewrite the section rather than patching the prose.

## Anti-patterns

| Anti-pattern | Why it destroys the method |
| --- | --- |
| Reviewer receives the chat transcript or a "context summary" | It inherits the designer's blind spots and starts agreeing |
| One reviewer does comprehension, adversarial, and readiness in a single pass | It is no longer zero-context by the second check; findings get anchored to the first reading |
| Goldfish asked to fix the code or rewrite the design | Blurs author and reviewer; the parent loses its own judgement |
| Review that returns only praise | Either the brief lacked a sceptical frame, or the reviewer was told the design was approved |
| Findings left unrecorded after discussion | The same defect returns, and nobody can reconstruct why the decision was made |
| Reviews treated as test results | A design can pass all three checks and still be wrong in production |
| Freshness claimed without fresh context | Dishonest evidence; mark the review as self-review instead |
