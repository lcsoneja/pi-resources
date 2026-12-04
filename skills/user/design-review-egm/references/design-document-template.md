# {{TITLE}}

| Field | Value |
| --- | --- |
| Slug | `{{SLUG}}` |
| Status | `{{STATUS}}` - draft / in review / approved / implemented / superseded |
| Author (Elephant) | `{{OWNER}}` |
| Date | {{DATE}} |
| Review log | see bottom of this document |
| Supersedes | none |

*One sentence: what changes for the user or the system if this is built.*

## Problem

*What is wrong or missing today, who is affected, and why it matters now. Include the forcing constraint (deadline, incident, dependency) if there is one.*

- **Goal:**
- **Non-goals:** *what this explicitly does not do*
- **Constraints:** *compatibility, budget, latency, policy, existing interfaces*
- **Success looks like:** *observable outcomes, not feelings*
- **Open questions:** *decisions not yet made, each with an owner*

## Technical Plan

*The design a competent engineer could implement without asking anything further. Name components, interfaces, data, and failure behaviour.*

- **Approach:** *the shape of the solution in a few paragraphs*
- **Components and responsibilities:**
- **Interfaces and data:** *inputs, outputs, schemas, contracts, versioning*
- **Failure handling:** *what happens on error, retry, partial success, rollback*
- **Observability:** *logs, metrics, health signals that prove it works*
- **Security and privacy:** *authn/authz, secrets, data retention, blast radius*
- **Scope boundary:** *the highest-level plan the reviewers should judge as a whole*

## Alternatives

*At least two considered and rejected, or the honest statement that none were. A document with no alternatives is a document that never questioned itself.*

| Option | Summary | Why rejected |
| --- | --- | --- |
| A (chosen) | | |
| B | | |
| C | | |

- **Do nothing / defer:** *what happens if this is not built now*

## Detailed Implementation

*File-by-file and ordered. This is the section that prevents surprise scope.*

| Step | Files to change | Change | Owner | Verify by |
| --- | --- | --- | --- | --- |
| 1 | | | | |

- **Migration / data changes:**
- **Rollout and rollback:**
- **Test plan:** *what must be true before this is considered done*
- **Risks and mitigations:**
- **Estimated effort and dependencies:**

## Evidence

*Links to files, tickets, measurements, and prior art this design relies on. No claim about existing behaviour without a pointer to the code or data that proves it.*

- *Add the evidence links here.*

## Review Log

*Filled by the Goldfish Protocol. Record rejected findings too, with the reason.*

| Date | Check | Reviewer | Verdict | Findings | Resolution |
| --- | --- | --- | --- | --- |
| | A - comprehension | | | | |
| | B - adversarial | | | | |
| | C - readiness | | | | |

## Approval

| Role | Name | Decision | Date |
| --- | --- | --- | --- |
| Author | | | |
| Approver | | | |

## Drift Log

*Every deviation from the approved design, recorded when it happens - with the reason.*

| Date | Section | Change and reason | Follow-up |
| --- | --- | --- | --- |
