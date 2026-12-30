---
name: smart-debugger
description: Diagnose reproducible bugs, intermittent failures and regressions in apps or storefronts. Use when behavior is wrong or a previous fix failed, including "yeh phir se toot gaya". Use the startup workflow for routine setup.
---

# Smart debugger

Capture the smallest failing case with expected and observed results. Confirm which build, route, viewport, data state or running process produced it. Preserve a baseline before editing. A screenshot establishes the symptom only.

Trace the first point where state diverges from the expected result. Choose the cheapest observation that separates plausible causes. Compare one working case while changing one variable at a time.

- Layout: compare computed bounds, wrapping and the containing block before changing offsets. For an overlapping countdown, check the longest label, a narrow viewport and the state after scrolling.
- Data: follow one sanitized example through input, request, response and rendered state. If the response is correct, check stale state and rendering before changing the API.
- Intermittent behavior: record event order and compare single versus repeated actions. Use fixtures or mocks for irreversible operations. Never replay a real payment, refund or customer notification to reproduce a bug.

For diagnosis-only requests, stop at the evidence and proposed fix. When fixing, change the smallest responsible layer. Rerun the original case and a nearby unaffected case. Add a regression test when the existing suite can capture the failure. If the first fix fails, revisit the hypothesis before adding another change.

Report the confirmed cause or remaining uncertainty, the change and the checks actually run. Distinguish simulated results from live verification.
