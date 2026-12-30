---
name: react-best-practices
description: Implement or refactor React components, fix stale state and effects, or investigate slow renders. Use for React-specific implementation decisions and performance work.
---

# React components and rendering

Check the installed React version, routing framework, existing data layer and test runner. Follow the project's component conventions and rendering model. Avoid introducing a second cache or migrating frameworks for a local fix.

## State and reuse

Trace one user action through event, state owner and rendered result. Keep transient state near the control. Lift shared state to the nearest common owner. Store a stable selection ID and derive the selected object, totals and button state during render. Handle a missing selection after filtering or refetching.

Extract a reusable component around a repeated behavior with a clear input and event contract. Preserve native control semantics, label associations and keyboard focus. Use stable data keys for reorderable rows. Use a new key deliberately when a change of identity should discard a draft.

## Effects and timing

Keep user-triggered writes in event handlers. Reserve effects for synchronization with external systems. Clean up subscriptions, timers and requests. Check dependency changes and repeated mount cycles. Ignore superseded results including stale errors and loading updates. For network behavior, use api-integration.

## Verify the change

Reproduce a specific interaction before optimizing. Measure commit duration and the affected subtree with the available profiler. Check broad context updates, repeated work and unstable props before adding memoization. Compare the same interaction and data afterwards. Report unmeasured gains as hypotheses.

For a reorderable editor, edit the second row, insert a row above it and verify the draft and focus stay with the original record. For async selection, switch A to B, resolve A last and confirm B remains visible. Run the relevant component tests and project checks.
