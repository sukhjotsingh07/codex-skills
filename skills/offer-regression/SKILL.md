---
name: offer-regression
description: Verify discount arithmetic, reward eligibility and cart contents against approved offer cases before release. Use for tier thresholds, gift removal, duplicate lines or inconsistent cart totals.
---

# Offer regression checks

Derive expectations independently from approved campaign terms. Record eligible units, exclusions, tier basis, stacking order, reward cap, rounding and currency. Keep estimates separate from confirmed allocations. When a rule is unknown, flag the missing input rather than inferring it from the implementation under test.

For each threshold exercise one below, exactly at and one above, then decrease quantities again. Include an unrelated item, repeated variant, paid and free units of one variant, stale response after a double tap, expired campaign and removal of a qualifier where applicable. Run both success and failure paths for a limited gift.

Use [the local comparison guide](cases.md) for deterministic expected versus observed cart snapshots. Keep fixtures synthetic or sanitized outside the published skill. Never construct observed values by copying expectations. For live checks compare the offer message, drawer, cart and checkout separately using authorized preview evidence. Stop before live payment or order submission.

Report the first divergent surface, expected and actual values and retest status. Separate a passing fixture from a verified checkout result.

For overlapping campaigns or mixed paid and gift lines, supply lineDiscount on every row of both snapshots using [the allocation format](cases.md). Verify the distribution even when the grand total matches. If only totals are available, label allocation unverified.
