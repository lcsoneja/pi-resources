---
name: fabric-capacity
description: "Use when planning, managing, monitoring, or troubleshooting Microsoft Fabric capacity, SKUs, quotas, throttling, surge protection, billing, or APIs. Do NOT use for Azure VM reservations or Fabric IQ."
---

# Microsoft Fabric Capacity

Use this skill for capacity-level planning and operations, not for authoring individual Fabric workloads. Treat SKU availability, pricing, feature support, roles, and API syntax as changeable; verify current Microsoft documentation before making recommendations.

## Workflow

1. **Classify the request:** sizing/licensing, capacity administration, workspace assignment, monitoring/troubleshooting, cost, or automation.
2. **Clarify context:** ask only for missing details that change the answer, such as F/P capacity type, SKU, region, workload mix, time window, symptom, or requested outcome. Never assume tenant access or live capacity state.
3. **Check source guidance:** use `references/coverage-and-sources.md` to locate official Microsoft Learn sources. Recheck the live page for prices, supported SKUs/features, preview status, roles, API versions, and command parameters. Cite the specific pages used.
4. **Plan from evidence:** base sizing and overload advice on workload requirements and Capacity Metrics evidence. Separate observed facts, assumptions, and recommendations. Don't prescribe resizing from a single utilization percentage.
5. **Protect cost and availability:** explain expected workload interruption, billing effects, reservations, and overage behavior before discussing a change. Treat overage thresholds as controls, not guaranteed hard spending caps.
6. **Separate reads from writes:** prefer read-only inspection first. Before a state-changing or spend-affecting operation, name the exact capacity, action, expected effect, and risk; require explicit user authorization. Never execute a change based only on an ambiguous request.
7. **Use current interfaces:** provide CLI, PowerShell, or REST examples only from current official references. Note required modules/extensions and permissions; don't assume they are installed or that credentials are available. Never ask users to paste access tokens or secrets.
8. **Handle uncertainty safely:** if docs, permissions, tenant data, or API behavior cannot be verified, state the limitation and give a safe read-only next step rather than inventing a value or retrying a write.

## Scope boundaries

- Cover Fabric capacity management, principally F SKUs, and explain P SKU differences when they affect Fabric features or operations.
- Mention A SKUs only to distinguish Power BI Embedded; don't route embedded-capacity administration here.
- Route Azure VM Capacity Reservation Groups to Azure compute guidance, and Fabric IQ/data-agent questions to their own guidance.
- Do not claim live utilization, current price, regional availability, or tenant configuration without an authorized current source.

## References

Resolve these paths relative to this skill directory:

- [Coverage map and source list](references/coverage-and-sources.md)
- [Capacity types, sizing, roles, and operations](references/capacity-operations.md)
- [Monitoring and troubleshooting](references/monitoring-and-troubleshooting.md)
- [Billing, overage, and command/API playbooks](references/billing-and-automation.md)

## Response format

For recommendations, give: **finding**, **evidence/source**, **recommended next step**, and **cost/availability/permission caveats**. For operational requests, show the read-only check first, then a clearly labeled change plan; ask for confirmation before executing any state-changing action.
