# Feature Plan Template

1. **Goal & Non-Goals:** State testable acceptance criteria and explicit exclusions.
2. **Module Decomposition:** Order modules by dependency (Schema/DB -> Core Logic -> API -> UI).
3. **Input-Process-Output (IPO):** For each module, list inputs, validation/transformation, and outputs/side effects.
4. **Edge Cases & Failures (min 3):**
   - Null/malformed input -> validation error schema
   - Network/IO failure or timeout -> retry/rollback or safe error state
   - Concurrency/authz boundary -> lock/idempotency check and 401/403 handling
5. **File Sequence & Verification:** Ordered file list plus smallest command/test proving each criterion.
6. **Clarifying Questions (1–3):** Ask only blocking questions; list remaining assumptions explicitly.
