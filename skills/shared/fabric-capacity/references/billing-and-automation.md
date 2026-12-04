# Billing, overage, and command/API playbooks

## Costs and reservations

- Fabric capacity is billed through Azure; prices and meters depend on region and current pricing. Use live [Fabric pricing](https://azure.microsoft.com/en-us/pricing/details/microsoft-fabric/) and [Azure billing reconciliation](https://learn.microsoft.com/en-us/fabric/enterprise/azure-billing); never quote a static price from this skill.
- Compare pay-as-you-go with the current Fabric capacity reservation terms and the organization's usage pattern. A reservation is a purchasing commitment, not a capacity-performance increase; verify current scope, term, region, and eligible usage before recommending or purchasing one.
- Capacity overage is a separate cost/performance control. The checked Learn page says it is enabled by default on new capacities, applies only to F SKUs, bills eligible overage at 3× pay-as-you-go, and uses a rolling threshold that is not a hard spend cap. Recheck the live page and actual capacity setting; do not promise a maximum bill from the threshold.
- Explain that pausing can still settle accumulated overage/smoothed usage and that resuming restarts billing. Reconcile Azure Cost Management meters with Capacity Metrics for the same time period.

Sources: [Fabric reservations](https://learn.microsoft.com/en-us/azure/cost-management-billing/reservations/fabric-capacity), [Azure billing](https://learn.microsoft.com/en-us/fabric/enterprise/azure-billing), [capacity overage](https://learn.microsoft.com/en-us/fabric/enterprise/capacity-overage-overview), [overage configuration](https://learn.microsoft.com/en-us/fabric/enterprise/enable-capacity-overage), [pricing](https://azure.microsoft.com/en-us/pricing/details/microsoft-fabric/).

## Quotas and on-demand billing

- Check the Microsoft Fabric CU quota for the Azure subscription and region before provisioning capacity or setting extra CU limits. Quota itself isn't billed, but quota availability constrains capacity and overage/on-demand settings. Follow the official quota request flow; do not promise approval or capacity availability.
- Distinguish provisioned shared capacity from on-demand billing categories. On-demand operations use separate Azure meters, and supported categories/preview status can change. The general category overview was marked preview during this source check; verify its live status before recommending a hybrid model.
- The checked Spark guide lists on-demand billing for Fabric F SKUs (including F0), not P SKUs or trial capacities; F0 requires explicit enablement. Recheck live requirements before applying this to a tenant. Use the Spark on-demand Metrics page for those charges.
- Do not infer a category's billing mode from a capacity SKU. When reading operation events, inspect the schema version and billing fields; if attribution is missing, report it as unknown.

Sources: [Fabric quotas](https://learn.microsoft.com/en-us/fabric/enterprise/fabric-quotas), [on-demand billing overview](https://learn.microsoft.com/en-us/fabric/enterprise/on-demand-billing), [configure Spark on-demand billing](https://learn.microsoft.com/en-us/fabric/data-engineering/configure-autoscale-billing), [Spark on-demand metrics](https://learn.microsoft.com/en-us/fabric/enterprise/metrics-app-on-demand-compute-for-spark-page), [capacity operation event schema](https://learn.microsoft.com/en-us/fabric/real-time-hub/explore-fabric-capacity-operation-events).

## Read-only CLI and PowerShell discovery

These examples are for inspection. Confirm the current CLI extension/module and command reference before use. The Azure CLI Fabric commands may install the `microsoft-fabric` extension on first invocation; tell the user before allowing an installation.

```text
az fabric capacity list --resource-group <resource-group>
az fabric capacity show --resource-group <resource-group> --capacity-name <capacity-name>
az fabric capacity list-skus
```

```powershell
Get-AzFabricCapacity -ResourceGroupName '<resource-group>' -CapacityName '<capacity-name>'
```

Sources: [Azure CLI capacity commands](https://learn.microsoft.com/en-us/cli/azure/fabric/capacity?view=azure-cli-latest), [Az.Fabric module](https://learn.microsoft.com/en-us/powershell/module/az.fabric/?view=azps-17.0.0).

## State-changing examples — never run without explicit authorization

Pausing/resuming, updating SKU, creating/deleting capacity, and assigning workspaces can interrupt workloads, change cost, or move data. First show the proposed target/action, expected impact, permissions, and a read-only verification. Ask for explicit authorization for that exact operation. If authorization is absent or ambiguous, provide guidance only.

Use the live command reference to confirm syntax immediately before offering a command. The following operation names were present in the checked official references; they are not approval to execute:

```text
az fabric capacity suspend --resource-group <resource-group> --capacity-name <capacity-name>
az fabric capacity resume --resource-group <resource-group> --capacity-name <capacity-name>
```

For PowerShell, the documented `Suspend-AzFabricCapacity`, `Resume-AzFabricCapacity`, and `Update-AzFabricCapacity` cmdlets support `-WhatIf`; use it for preview, but do not treat a preview as authorization to apply.

## REST operation references

- ARM create/update uses `PUT /subscriptions/{subscriptionId}/resourceGroups/{resourceGroupName}/providers/Microsoft.Fabric/capacities/{capacityName}?api-version={current-version}`. The checked stable reference was `2023-11-01`; recheck the live version and schema.
- ARM suspend and resume use the corresponding `.../capacities/{capacityName}/suspend` and `/resume` operations. Follow the current response/async-operation guidance.
- Workspace assignment is a separate Fabric REST API: `POST https://api.fabric.microsoft.com/v1/workspaces/{workspaceId}/assignToCapacity`. The API requires the documented capacity and workspace roles/scopes and has migration limitations.

Never put access tokens, tenant identifiers, or secrets into shared examples. Do not execute REST writes or CLI/PowerShell mutations unless the user explicitly authorized the exact action and the available tool is intended for it.

Sources: [capacity ARM REST API](https://learn.microsoft.com/en-us/rest/api/microsoftfabric/fabric-capacities?view=rest-microsoftfabric-2023-11-01), [suspend](https://learn.microsoft.com/en-us/rest/api/microsoftfabric/fabric-capacities/suspend?view=rest-microsoftfabric-2023-11-01), [resume](https://learn.microsoft.com/en-us/rest/api/microsoftfabric/fabric-capacities/resume?view=rest-microsoftfabric-2023-11-01), [workspace assignment](https://learn.microsoft.com/en-us/rest/api/fabric/core/workspaces/assign-to-capacity).
