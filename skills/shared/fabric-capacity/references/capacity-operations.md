# Capacity types, sizing, roles, and operations

Use this reference for capacity selection, access, workspace placement, and lifecycle questions. The live Microsoft Learn pages take precedence over this summary.

## Distinguish capacity types

- A Fabric capacity is a tenant resource pool measured in Capacity Units (CUs). Do not confuse it with a per-user license.
- F SKUs are Fabric capacities. P SKUs are Power BI Premium per-capacity SKUs; their Fabric feature support and management options differ. Check the live [feature-by-SKU matrix](https://learn.microsoft.com/en-us/fabric/enterprise/fabric-features) before answering a feature or operation question.
- Power BI Embedded A SKUs are not a general Fabric capacity target. Route A-SKU administration elsewhere unless the user only needs a comparison.
- Do not assume trial, F, and P capacities share the same features, limits, or change operations.

## Size and plan

1. Ask about workloads, data scale, concurrency, batch windows, performance target, region, and budget where relevant.
2. Prefer observed workload consumption over generic SKU recommendations. Review the Capacity Metrics app and its workload/timepoint details; distinguish steady load from short spikes.
3. Use the Fabric SKU Estimator only with its live preview status and supported-workload caveats. Treat its result as an estimate, not a guarantee.
4. Check Fabric CU quota for the subscription and region before provisioning or recommending extra overage/on-demand limits; quota is a ceiling, not a billable resource.
5. Compare the proposed SKU against the live feature matrix, regional availability, billing model, and any reservation coverage. Do not embed static prices or SKU tables in answers.
6. Recommend workload optimization or scheduling when evidence supports it; do not make resizing the default fix.

Sources: [Licenses and capacity](https://learn.microsoft.com/en-us/fabric/enterprise/licenses), [plan capacity size](https://learn.microsoft.com/en-us/fabric/enterprise/plan-capacity), [SKU Estimator](https://learn.microsoft.com/en-us/fabric/enterprise/fabric-sku-estimator), [buy capacity](https://learn.microsoft.com/en-us/fabric/enterprise/buy-capacity), [Fabric quotas](https://learn.microsoft.com/en-us/fabric/enterprise/fabric-quotas).

## Roles and workspace placement

- Distinguish Fabric administrator, capacity administrator/contributor, workspace administrator, and Azure resource permissions. Ask which task is blocked; don't recommend broad roles when a narrower role is documented.
- Before assigning or moving a workspace, verify source/destination capacity state, SKU support, region, workspace contents, and migration restrictions.
- The Assign To Capacity REST API documents capacity contributor or capacity admin plus workspace admin permissions, with delegated scopes `Capacity.ReadWrite.All` and `Workspace.ReadWrite.All`. Check its current permission section before use.
- Non-Power BI Fabric items have cross-region migration limitations. Avoid scaling or pausing either capacity while a reassignment is in progress; use the linked troubleshooting guide.

Sources: [Fabric admin roles](https://learn.microsoft.com/en-us/fabric/admin/roles), [capacity settings](https://learn.microsoft.com/en-us/fabric/admin/capacity-settings), [reassignment restrictions](https://learn.microsoft.com/en-us/fabric/admin/portal-workspace-capacity-reassignment), [Assign To Capacity API](https://learn.microsoft.com/en-us/rest/api/fabric/core/workspaces/assign-to-capacity).

## Resize, pause, and resume

- Verify the current SKU, active state, planned workload window, assigned workspaces, budget, and user's requested target before proposing a change.
- The current feature matrix lists F/P differences for pause/resume, on-demand resizing, and Power BI autoscale. Recheck it; never generalize a feature from one capacity type to another.
- Explain that resize operations can affect running operations and may take time. Check the current scale guide for SKU-boundary effects and the required Azure permissions.
- Explain that pausing makes assigned content unavailable; resuming restores availability and billing. Pausing can also settle remaining cumulative overages/smoothed operations onto the Azure bill. Verify current behavior and the capacity's actual configuration before recommending a schedule.
- Do not execute resize, pause, resume, workspace reassignment, create, or delete operations without explicit authorization for the exact target and action.

## Surge protection

- Treat capacity-level and workspace-level surge protection as controls with real workload impact: they can reject background operations or block a workspace to preserve interactive resources. Do not describe them as cost-free or impact-free.
- Check the live thresholds, exceptions, workload coverage, workspace impact, and documented capacity-admin permissions before recommending a change. The linked update API requires capacity administrator permission and delegated scope `Capacity.ReadWrite.All`. Do not copy threshold numbers or behavior without rechecking the current guide.
- Verify whether mission-critical/workspace exceptions apply to the exact scenario; do not assume they bypass capacity-level controls.

Sources: [surge protection](https://learn.microsoft.com/en-us/fabric/enterprise/surge-protection), [surge protection REST API](https://learn.microsoft.com/en-us/rest/api/fabric/core/surge-protection/update-capacity-surge-protection).

Sources: [scale capacity](https://learn.microsoft.com/en-us/fabric/enterprise/scale-capacity), [pause/resume](https://learn.microsoft.com/en-us/fabric/enterprise/pause-resume), [monitor paused capacity](https://learn.microsoft.com/en-us/fabric/enterprise/monitor-paused-capacity), [feature matrix](https://learn.microsoft.com/en-us/fabric/enterprise/fabric-features).
