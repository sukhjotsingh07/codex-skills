---
name: file-processing
description: Implement large file downloads, streaming imports or media processing where memory limits, timeouts and cleanup matter.
---

# File processing

Map where bytes enter, accumulate and leave. Prefer the runtime's streaming interfaces for incremental consumers. Bound concurrent streams and actual bytes read, including when size metadata is absent. Respect backpressure. Avoid buffering a full response solely to compute a summary.

Keep cancellation and deadlines active through body consumption and final output. Release timers and handles in cleanup paths. Write to a separate temporary file when producing durable output and promote it only after successful completion. Never replace a valid output with a partial result.

Use synthetic chunks to test normal completion, empty input, delayed body after fast headers, interruption and oversize input. Compare streaming and reference results on small fixtures. Confirm failure leaves no misleading success state.
