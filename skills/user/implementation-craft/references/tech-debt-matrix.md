# Tech Debt Matrix

| Debt Type | Common Signals |
|---|---|
| Code | Duplicated logic, deep nesting, oversized functions, magic constants |
| Architecture | Tightly coupled layers, wrong data store, missing interface seams |
| Test | Missing regression tests, flaky assertions, untested error paths |
| Dependency | Outdated packages, unmaintained libraries, known CVEs |
| Docs / Infra | Missing runbooks, manual deploys, absent CI checks |

Priority formula: `(Impact [1-5] + Risk [1-5]) * (6 - Effort [1-5])`.
