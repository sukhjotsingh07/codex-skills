---
name: shopify-app-development
description: Build Shopify app features including Admin GraphQL operations, webhook processing, billing, app extensions and Shopify Functions. Use shopify-app-setup for installation and OAuth troubleshooting.
---

# Shopify app development

Identify the app framework, pinned API version, distribution model, scopes and extension targets. Verify supported operations and eligibility against current official Shopify documentation for that version. Keep theme-only edits separate.

Resolve the shop from verified app context. Scope storage and jobs by shop. Choose the appropriate online or offline session for the operation. For GraphQL, handle transport failures, top-level errors and mutation userErrors separately. Inspect cost and throttle data before scheduling retries.

For webhooks, use the framework verifier on the original request before processing. Persist a deduplicated delivery or durable job before acknowledgement. Test duplicates, out-of-order events and uninstalled shops. Reconcile stale state against the authoritative resource.

For billing, verify entitlement server-side after redirect and test cancellation in test mode. For Functions, run input fixtures covering eligibility boundaries and competing discounts. For UI extensions, preview on the intended surface and check missing data.

Run relevant checks on a development store or local fixtures. Report required scope changes, app release steps and any untested live behavior.
