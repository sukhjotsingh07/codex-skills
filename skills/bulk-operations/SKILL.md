---
name: bulk-operations
description: Design batch imports, mass updates and resumable admin actions with progress, cancellation and partial failures.
---

# Batch jobs

Freeze the intended selection by stable ID and scope. Distinguish this page from all matching records. Show eligible, excluded and duplicate counts in a dry run before authorized writes. Never expand a selection when a filter changes.

Derive chunk size and concurrency from provider limits. Keep a minimal checkpoint of confirmed IDs and the operation version. Count successes, rejected rows and uncertain outcomes separately. Cancellation stops queued work. Reconcile in-flight requests before reporting what changed.

Resume only against the same account, selection and operation. For a changing dataset, compare current eligibility and version with the approved snapshot. Report conflicts separately and skip changed rows when the original action no longer applies. Retry confirmed failures when safe and reconcile uncertain writes first. Test a partially failed chunk, interruption after submission, repeated input and cancellation using fixtures. Verify final counts against the original unique selection.
