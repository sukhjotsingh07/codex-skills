---
name: api-integration
description: Connect frontend or backend code to REST or GraphQL services, including response mapping, pagination, timeouts, retries and loading states. Use shopify-app-setup for Shopify installation or OAuth setup.
---

# API integration

Locate the active client and the service contract. Verify method, route, auth boundary, API version, input shape, pagination and error envelope against project code and current provider documentation when needed. Keep credentials on the server and redact request logs. Use synthetic fixtures for writes during tests.

## Response handling

Normalize provider responses at the boundary. Distinguish cancellation, network failure, HTTP failure, application errors, empty success and invalid payload. Handle no-content responses before parsing JSON. Check GraphQL errors even on HTTP success and surface partial results only where the UI can label incomplete data.

For lists, reset the cursor when filters change. Stop on the provider's terminal marker and guard against repeated cursors. Scope cached results to account and query. Avoid duplicate rows when pages overlap.

## Concurrency and recovery

Use a bounded deadline. Cancel obsolete reads where supported and gate every state update on the latest request identity. For a refresh failure, keep usable data clearly marked stale. Preserve form input after a rejected submission.

Retry only transient failures when replay is safe. Honor provider retry delays within the time budget, use bounded backoff with jitter and avoid layering retries over SDK retries. Stop on validation errors. For a write with an unknown outcome, reconcile status first. Reuse the same operation key only under a documented idempotency contract. A disabled button alone cannot protect against a duplicate server action.

## Verification

Choose relevant cases from success, empty result, permission failure, rate limit, malformed body, timeout after write, stale response and partial data. Mock delays and record attempt counts. Assert visible recovery and final state. Separate fixture evidence from a live read. Never infer a successful write solely from an optimistic screen.

For downloads, keep the deadline active until the response body finishes or fails. Clear the timer in finally. Test immediate headers with a delayed body and a normal fast response. Confirm a timeout cannot be reported as a successful download.
