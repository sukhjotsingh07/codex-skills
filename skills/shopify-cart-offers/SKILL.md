---
name: shopify-cart-offers
description: Implement or debug Shopify cart, bundle, gift, discount, and Buy Now behavior in existing storefront code.
---

# Shopify Cart and Offers

Translate the requested promotion into eligibility, threshold basis, included items, reward, and applicable templates or collections. Identify where the price or reward is enforced. Keep messaging and progress indicators aligned with that enforcement. A Liquid or JavaScript display change alone does not implement a checkout discount.

- Trace the existing entry points that matter to the request. PDP Add to Cart, drawer quantity controls, and direct checkout may follow different paths or use different providers.
- Keep offer-specific behavior on the intended template or collection. Preserve existing buttons and checkout routes unless the request changes them.
- When debugging AJAX cart updates, trace the mutation, the returned cart or section data, and each surface that renders quantity or price. Reconcile from confirmed cart state and guard against stale responses during rapid updates. Reuse existing cart rendering and check for redundant requests when diagnosing slow controls.
- For bundles or gifts, verify selected variant IDs, quantities, gift limits, and behavior when shoppers remove items or fall below the threshold. Where relevant, check just below, at, and above the threshold and check a regular product outside the campaign.
- Test storefront and checkout handoff within the available environment. Report separately what is wired in theme code and what requires a Shopify discount or connected checkout configuration. Stop before submitting customer details on a live store, authorizing payment, or placing an order.


## Offer decisions and consistency

Trace the customer's existing selection, required additions, reward, cost and action destination before editing. Share offer behavior across relevant entry points. For Ikahi collection offers, keep the shopper on the collection screen and preserve their scroll position. Keep direct checkout separate from cart mutations.

Follow current campaign rules. For the cream-with-lotion offer, exclude reward units from the paid lotion count. Distinguish paid and gift units of the same variant. Count existing items once, include completed groups in progress and prioritize missing mandatory gifts over a new upsell. When gifts are required, handle removal, replacement and reduced eligibility before checkout. Keep mandatory gifts distinct from optional rewards when deciding whether to offer a skip action.

Show one prominent total with supporting arithmetic in price details. Clearly identify an offer estimate when it differs from the Shopify subtotal. Distinguish merchandise value from savings and verify the source of comparison prices. A badge or simulated handoff cannot confirm a checkout discount.

When promotions overlap, derive expected totals for each alone and together from the configured stacking rules. Test both application orders and remove one qualifying item. Compare line allocations, final total and progress messaging across surfaces. For conflicting incentives, build a small table for A alone, B alone, both and neither. Record the configured winner or combination, qualifying subtotal before and after each application, affected lines and remaining payable amount. Verify the losing message disappears. Include a tie, a code removed after qualification and a gift sharing a paid variant. Use offer-regression with explicit lineDiscount values to catch a correct grand total assigned to the wrong products. If stacking rules are unavailable, report the uncertainty instead of assuming discounts combine.
