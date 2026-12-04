# QA, Incident & Beta Checklists

## Incident Severity

| Level | Criteria | Action |
|---|---|---|
| SEV1 | Total outage / critical data risk | Mitigate immediately, isolate blast radius, verify recovery |
| SEV2 | Major degradation affecting core flow | Mitigate/patch urgently, add regression check |
| SEV3 | Partial or non-critical failure | Reproduce, fix root cause, add regression test |
| SEV4 | Minor cosmetic or low-impact defect | Schedule normal targeted fix |

## Exploratory Beta Testing

- Test happy path plus empty, invalid, boundary, duplicate, offline, permission-denied, and cancel/retry paths.
- For browser flows, run `scripts/with_server.py --help` first and adapt `examples/` Playwright patterns.
- Report exact repro steps, expected vs. actual result, environment/platform tested, and untested areas.
