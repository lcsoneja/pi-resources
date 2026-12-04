# Architecture & Local App Checklist

## Module & API Design

- Separate domain rules from HTTP/CLI handlers, DB queries, and UI state.
- Name modules by domain capability (`SessionStore`, `InvoiceCalculator`), not `utils` or `helpers`.
- Define functional targets, latency/scale bounds, storage choice, idempotency, retries, and error payloads before coding.

## Local Server + Dashboard Pattern

- Map every UI action to an explicit HTTP endpoint or WebSocket message before implementation.
- Bind to a fixed localhost port, fail fast if in use, serve static UI cleanly, and handle SIGINT/SIGTERM shutdown.
- Keep assets, configs, and `.bat`/CLI launchers relative to the app folder with no hardcoded user paths.

## Prototype Guardrails

- Commit/snapshot before major edits, scan for leaked secrets, validate untrusted input, and run real smoke tests before shipping.
