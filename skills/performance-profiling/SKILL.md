---
name: performance-profiling
description: Diagnose runtime latency, slow queries, CPU hotspots, memory growth and render bottlenecks using profiles and repeatable benchmarks. Use core-web-vitals for field metric audits.
---

# Performance profiling

Define one reproducible workload and a user-visible metric. Record build mode, dataset size, concurrency, device and cache state. Separate cold starts from warm runs. Capture multiple baseline samples and note variability.

Follow the slow request or interaction across boundaries. Use a CPU profile for busy time, spans for waiting, query counts and read-only plans for database work, and a render trace for repeated UI commits. For suspected leaks, repeat a mount and teardown cycle and compare retained objects after equivalent collection points.

Form one falsifiable hypothesis. Change one variable, rerun the same workload and compare distributions, sample counts and resource tradeoffs. Check output correctness and a second workload for regressions. Avoid percentile claims from tiny samples.

Report the measured delta with units, evidence for the cause and remaining uncertainty. If measurement is unavailable, label the diagnosis provisional and supply the exact reproduction command.
