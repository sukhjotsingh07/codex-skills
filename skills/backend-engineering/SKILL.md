---
name: backend-engineering
description: Implement server-side business logic, authenticated endpoints, database migrations and background jobs. Use api-integration for client-side consumption.
---

# Backend engineering

Trace one request from route to storage and back. Identify the authenticated actor, tenant, resource owner and business invariant. Match existing validation, authorization and error conventions. Derive ownership from trusted session data and scope reads and writes before returning records.

For writes, identify what must succeed together. Enforce uniqueness at the database boundary. Use a transaction for related changes and a durable handoff for external effects. For retryable commands, scope the idempotency key to actor and operation, reject conflicting payloads and replay the original outcome.

For a required column on populated tables, introduce a compatible schema, update writers, backfill in bounded batches and verify missing values before enforcing the constraint. Check old readers before removing fields.

Test success, invalid input, cross-tenant access, simultaneous duplicate submissions and interrupted writes against isolated data. Verify stored state and side-effect counts alongside HTTP responses.
