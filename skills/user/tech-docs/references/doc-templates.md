# Technical Documentation Templates

## README

- Overview (what it does and why)
- Quickstart (<5 minutes to first run)
- Configuration (env vars, flags, ports)
- Test/Build commands & Contributing

## API Docs (`docs/api/`)

- Extract method, path, auth, request params/body, response schema, status codes, and curl/JSON examples directly from route definitions.
- Generate `docs/api/openapi.json` and `docs/api/README.md` when requested.

## Runbook

- Trigger / Symptom -> Prerequisites & Access -> Ordered Steps -> Verification Check -> Rollback -> Escalation.

## Changelog

- Group verified commits from `git log` into **Added**, **Improved**, and **Fixed** user-facing notes.
