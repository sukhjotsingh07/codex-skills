---
name: dashboard-engineering
description: Build or optimize analytics dashboards, KPI counts and filtered breakdowns. Use for mismatched chart totals, repeated scans or slow reporting views.
---

# Dashboard metrics

Define the population, unit of counting, timezone, date boundaries and status rules. Trace filters from the visible selection to each chart. Check whether a join multiplies rows before counting unique entities. For combined rates, aggregate the underlying numerator and denominator across disjoint groups and test unequal group sizes and a zero denominator. Check whether a metric includes unknown categories that are absent from the legend.

Accumulate totals in one pass keyed by stable identifiers where practical. Join back to the configured category list to preserve zero rows and intentional ordering. Keep unknown rows in overall totals according to the existing contract. Sort display rows separately. Cache only with complete dependencies and a measured reason.

Compare against a simple reference calculation for empty, filtered, duplicate-label and missing-category fixtures. Verify drill-downs show the records behind the clicked count. Measure computation and rendering separately before claiming a speed gain.
