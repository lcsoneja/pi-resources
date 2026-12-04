# Code & App Review Checklist

## 4-Pass Code Review

1. **Security (Critical):** SQL/command/path injection, auth/authz bypass, XSS/CSRF/SSRF, hardcoded secrets, unsafe deserialization, missing input validation.
2. **Correctness (Critical):** Off-by-one/logic errors, race conditions, null/undefined paths, swallowed exceptions, contract/type mismatches.
3. **Performance (Major):** N+1 queries, blocking calls in async paths, unbounded payloads, missing indexes or caching.
4. **Maintainability (Minor):** Duplicated code, excessive complexity, unclear naming, missing error context.

## App Quality Journeys

- Inspect initial, loading, empty, error, offline, cancel/retry, and permission-denied states.
- Check keyboard navigation, visible focus, actionable error text, and minimal sensitive data exposure.

## Output Template

`[SEVERITY] file:line — Issue | Suggested fix: ...`

Severities: `CRITICAL`, `MAJOR`, `MINOR`, `SUGGESTION`.
