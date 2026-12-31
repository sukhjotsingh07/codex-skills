---
name: shopify-qc
description: Audit a Shopify storefront or theme preview for navigation, catalog, responsive layout, offers, cart, and checkout handoff issues. Use for storefront QA, prelaunch checks, or targeted purchase-flow regression testing.
---

# Shopify QC

Audit the supplied storefront or theme preview within the requested scope. If the target is missing, ask for the URL. Preserve the preview context across navigation and verify that it remains active before attributing a finding to the preview. Redact access tokens, checkout session identifiers, and customer information from evidence.

## Coverage

Choose the checks relevant to the request. For a broad audit, cover the main templates and purchase paths on desktop and mobile. If the catalog is large, sample across templates, collections, and variant states and report the sample. Enumerate all reachable items when exhaustive coverage is requested and feasible.

- **Navigation and discovery** — Check homepage links, menus, search, collection filters, footer, and policy links. Look for broken links and missing assets.
- **Catalog** — Check representative product and collection pages. Compare variant selection, availability, media, displayed price, and the item added to cart. Include an unavailable variant when present.
- **Responsive layout** — Check menus, overlays, tap targets, clipping, and sticky controls at the viewport sizes used. Include obvious accessibility or metadata defects when relevant.
- **Offers and cart** — Compare advertised terms with eligible and ineligible cart states where practical. Verify variant, quantity, line prices, discounts, totals, and messaging after updates. Use supplied or publicly advertised discount codes.
- **Checkout handoff** — Check whether the cart reaches checkout with the expected items, totals, and visible shipping or payment messaging. Check return navigation when relevant.

Use a fresh session or a disposable cart when available. Avoid modifying an existing shopper cart. Stop before any step that places an order, authorizes payment, or requires submitting customer details on a live store. Use supplied test data only in an explicitly designated test environment. Store settings, theme editing, and publishing are outside the audit scope. If access or data is missing, record the blocked check and continue with the rest of the audit.

## Report

Start with the overall verdict and the coverage actually tested, including viewport sizes and any sample limits. For each confirmed defect, include severity, storefront URL with sensitive values redacted, reproduction steps, expected and observed results, and a practical recommendation. Attach screenshots when they clarify the defect.

- **Critical** — The purchase path is blocked or a systematic pricing error materially changes what shoppers are charged.
- **High** — A major shopper function fails or a key segment cannot complete an important step.
- **Medium** — A noticeable functional, content, or layout issue with limited impact or a viable workaround.
- **Low** — A minor polish or consistency issue.

Summarize passed, blocked, and untested areas. Keep suspected causes distinct from observed behavior.


## Offer UI review

Check rendered screens as a shopper on a short mobile viewport such as 360 x 640 and on desktop. Inspect spacing, image crops, price alignment, line wrapping and whether the next action is obvious. Test tap targets, sticky controls, safe areas and preview toolbar overlap before and after scrolling.

For changed bundle flows, exercise relevant boundaries. For a four-item offer consider 1, 2, 3, 4, 5 and repeated groups. Check repeated scents, mixed campaigns, partial selection, removal, back, reopen and double taps. Verify item identities and quantities in the resulting cart or checkout payload. Include an unaffected product. Distinguish visual checks, simulated handoff and verified checkout results.

For performance changes, compare the same preview, viewport and cache conditions. Check hidden media downloads and verify deferred content works when revealed.

For a responsive audit, use available browser automation to repeat the same shopper journey at mobile, tablet and desktop sizes, for example 360 x 640, 768 x 1024 and 1440 x 900. Record actual viewport dimensions. Check horizontal overflow and whether the primary action is obscured. Inspect screenshots before calling an automated warning a defect. Mark unavailable sizes as untested.

For a storefront quality audit, record the landing URL without sensitive parameters, template, selected variant, cart state and device conditions. Compare the same journey after a fix. If a lab score improves but the original task still fails, keep the defect open. Separate lab measurements from real-user data.

For cross-browser requests, record browser, device, OS, viewport and real versus emulated for each run. Use the same preview and reset the test cart between journeys. Compare Safari on iOS and Chrome on Android with desktop Chromium and Firefox where available. Prioritize sticky bars with browser chrome moving, drawer scroll lock, back navigation, variant taps and pending cart writes. Desktop WebKit alone cannot verify iPhone behavior. Report unavailable combinations as untested.
