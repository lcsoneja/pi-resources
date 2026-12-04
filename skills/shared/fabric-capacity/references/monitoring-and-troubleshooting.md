# Capacity monitoring and troubleshooting

Use this sequence to diagnose a reported slowdown, overload, rejection, or unexpected capacity charge. Ask for the capacity/SKU, affected workload, time window and time zone, symptoms, and whether the issue is ongoing.

## Inspect evidence

1. Use the latest Microsoft Fabric Capacity Metrics app when available. Confirm its installed version, report time range, and workspace/capacity context.
2. Review utilization over time, workload/item consumption, operations, and the selected timepoint. The app's historical scope and visuals have limitations; read the linked page before interpreting exported or missing data.
3. Do not equate utilization above 100% with throttling. Check the throttling visual and interactive/background operation details; identify delayed or rejected requests and carried-forward usage.
4. Separate shared capacity CU consumption from enabled on-demand billing categories. Use the app's on-demand compute view where applicable.
5. Use the Monitor hub only if its current availability and preview/GA status are confirmed. It is an additional admin view, not proof that all metrics are current or complete.
6. For proactive alerts, check current Fabric Real-Time hub capacity overview events, Activator templates, and capacity operation events. Confirm event availability and permissions before designing an alert.

## Diagnose before recommending a change

- Look for the specific workload, item, operation, and timepoint driving consumption; compare normal and incident windows.
- Check whether the cause is sustained load, a burst, concurrency, inefficient workload behavior, throttling, overage settings, or a separate memory/feature limit.
- Use the official optimization guidance for workload-specific tuning. Only suggest a SKU increase, workspace redistribution, overage change, or schedule change when the evidence supports it; explain trade-offs and obtain approval before changing anything.
- If data is stale, unavailable, sampled, or the user lacks access, say what cannot be concluded and request an authorized export/screenshot or a read-only check. Never invent tenant metrics.
- When reading capacity operation events, inspect `dataschemaversion`. If `billingMode` is absent or unrecognized, classify billing attribution as unknown; do not infer it from the SKU or a fixed list of billing categories.

## Important interpretation notes

- A rejected operation may have limited detail because it never started; do not infer its full resource usage from the rejection record.
- Overage may prevent some throttling while adding charges; it does not add the capacity's normal compute resources or fix memory/concurrency limits.
- Capacity state events and paused-capacity timepoints can appear with delay or unusual labels. Compare the live documentation before declaring a paused capacity active or throttled.

Sources: [Capacity Metrics app](https://learn.microsoft.com/en-us/fabric/enterprise/metrics-app), [throttling and smoothing](https://learn.microsoft.com/en-us/fabric/enterprise/throttling), [optimization](https://learn.microsoft.com/en-us/fabric/enterprise/optimize-capacity), [Monitor hub](https://learn.microsoft.com/en-us/fabric/admin/monitoring-hub-capacity), [paused capacity](https://learn.microsoft.com/en-us/fabric/enterprise/monitor-paused-capacity), [capacity overview alerts](https://learn.microsoft.com/en-us/fabric/real-time-hub/set-alerts-fabric-capacity-overview-events), [capacity operation events](https://learn.microsoft.com/en-us/fabric/real-time-hub/explore-fabric-capacity-operation-events), [Spark on-demand metrics](https://learn.microsoft.com/en-us/fabric/enterprise/metrics-app-on-demand-compute-for-spark-page).
