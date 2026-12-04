---
name: web-research
description: Use when external web docs, URLs, or current facts are required. Do NOT use for questions already answered by local files or repo code.
---

# Web Research

1. MUST check whether local repo files answer the question before making web calls.
2. MUST use the narrowest retrieval step first (see `references/tavily-commands.md`):
   - Quick lookup -> `web_search` or `tvly search`
   - Known URLs -> `fetch_content` or `tvly extract`
   - Unknown doc paths -> `tvly map` before `tvly extract`
   - Scoped doc tree -> `tvly crawl` with explicit path filters
   - Deep cited comparison -> `tvly research`
3. MUST prefer primary official docs, specs, and source repos over secondary summaries.
4. MUST cite exact URLs and separate verified facts from paywalled, missing, or unverified claims.
5. NEVER fabricate API signatures, benchmark numbers, or CLI flags not observed in fetched sources.
