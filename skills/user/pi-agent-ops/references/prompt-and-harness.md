# Prompt Hardening & Harness Benchmark Checklist

## Prompt Hardening

1. Audit ambiguities, missing I/O contracts, unstated edge cases, and failure modes.
2. Rewrite with strict role boundaries, explicit constraints, and verification gates.
3. Output the hardened prompt in a clean `markdown` block and list top neutralized failure modes.

## Harness Benchmark Audit

- Pin identical model, provider, reasoning settings, tools, prompts, and verifier across harnesses.
- Audit context contamination (skills, AGENTS.md, MCP tools, extensions).
- Report provider-logged tokens, cost, latency, and pass rates as medians across repeated trials.
