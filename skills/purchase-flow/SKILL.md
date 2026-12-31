---
name: purchase-flow
description: Coordinate a full storefront buying journey from landing page to checkout handoff for end-to-end redesigns, conversion reviews or release checks. Avoid broadening a single-component fix.
---

# Purchase journey

Identify the shopper's intended purchase and the entry page. Choose one ordinary purchase as a control and one eligible offer journey. For review requests leave files unchanged. For implementation requests keep existing routes, merchant settings and checkout provider unless the requested change requires otherwise.

1. On the landing page, check whether the shopper can identify the product, price, eligibility and next action. Remove competing actions only when they obscure the task. Never invent reviews, deadlines, scarcity or savings.
2. Follow selection into the cart. Track the chosen variant, quantity, paid versus gift units, visible cost and next action at every transition. Use variant-picker for selection issues and offer-regression for price disagreements.
   For a pack picker, record the expected product and variant for each pack before testing. Start fresh to check defaults, then toggle each add-on on and off and switch back to the first pack. Compare displayed units, submitted quantities and fulfilled gifts separately. Capture the request before the provider call. A mock verifies the request only. Confirm discount and gift application from the resulting checkout or mark them unverified.
   For an optional pre-checkout offer, test Accept, Skip and Close separately for each pack. Accept sends the chosen pack and add-on once. Skip sends only the chosen pack at its original total. Close or Escape sends nothing and restores focus and selection. Reopen after switching packs and check both totals. If the add-on is unavailable, verify the base purchase still works.
3. Interrupt the flow. Close and reopen the drawer, navigate back, remove an item and recover from a simulated failed request. Check that progress and focus recover without a duplicate add. Compare direct Buy Now separately when present.
4. Verify the last safe checkout state. Record changes in currency, shipping, taxes and discount basis separately. Use shopify-qc for broader coverage. Do not enter customer data or place a live order.
5. Prioritize blocked purchases and incorrect charges first. For conversion ideas, state the observed friction, proposed change, success measure and a guardrail such as checkout errors. Label projected improvements as hypotheses. Never publish experiments or add tracking without authorization.

Deliver a short table with step, device, observed result, evidence and status. Mark unavailable states untested. For fixes rerun the failing journey and control under the same conditions.

With a delayed cart write, try checkout while a quantity change or removal is pending. Include a removed row whose control is no longer visible. Verify checkout waits for confirmed state or reconciles it before proceeding. Reject the write and check recovery before retrying checkout.
