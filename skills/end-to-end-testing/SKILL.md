---
name: end-to-end-testing
description: Create, run or stabilize automated browser tests for complete user journeys, persistence and regressions across screens. Use for Playwright, Cypress or the existing E2E runner.
---

# End-to-end testing

Find the runner configuration, base URL, fixture lifecycle and CI command. Define the starting role, action and observable outcome. Use isolated accounts and unique records per worker. Route checkout, email and other irreversible effects through test providers.

Exercise real navigation and controls. Prefer role and accessible name, then stable test IDs. Wait for the resulting UI state instead of sleeping. For saved changes, reload or start a fresh session and assert the persisted result. Identify mocked boundaries explicitly.

Cover the critical success path and a relevant failure such as a rejected save followed by retry. Check that retry creates only one record. Clean up only test-owned records even after failure.

Run the focused case and adjacent suite. For flakes, compare traces, requests and fixture state across repeated isolated and parallel runs before increasing timeouts. Report commands, browser coverage, failures and skipped dependencies. Redact sensitive traces.
