---
name: pi-agent-ops
description: Use when orchestrating Pi subagents, building MCP servers, or hardening prompts and harnesses. Do NOT use for ordinary single-agent app coding.
---

# Pi Agent Ops

1. MUST delegate to subagents only for independent tracks or fresh-context review; NEVER fan out small, tightly coupled edits.
2. MUST keep scope, arbitration, one-writer-per-worktree, and final acceptance in the parent session per `references/multi-agent-orchestration.md`.
3. MUST pass role-approved models only; NEVER substitute unapproved models or let children spawn children without authorization.
4. MUST load `references/mcp/mcp_best_practices.md` plus `python_mcp_server.md` or `node_mcp_server.md` and `evaluation.md` before building MCP servers.
5. MUST consult `references/llm-agents.md` for LLM/tool patterns and verify current official docs before quoting model IDs or pricing.
6. MUST restrict typed delegates (`jev` / Decisions API) to bounded choice/classification/scoring with supplied facts; NEVER use for open-ended generation.
7. MUST follow `references/prompt-and-harness.md` when auditing prompts or comparing agent harnesses.
