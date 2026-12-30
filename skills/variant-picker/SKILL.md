---
name: variant-picker
description: Design or fix product options, swatches, size selectors, variant-dependent prices and quick-add behavior. Use when a selection can change the item actually added.
---

# Variant picker

Map the purchased item from option values to the authoritative variant ID. Identify the initial selection source, direct product link, available combinations and selling plan if relevant. Keep selection state separate for every product card, modal and repeated section.

- Distinguish a nonexistent combination from a sold-out variant. Explain unavailable choices without relying on color. Preserve valid options when another option changes. Never substitute a different purchasable variant silently.
- Update image, accessible selection label, price, comparison price, stock, form ID and sticky action from the same resolved selection. Scope URL updates to the product page. Ignore stale responses when a shopper switches quickly.
- For keyboard users expose the option group name, selected state and visible focus. Preserve focus after a section refresh. When no complete purchase is possible, show which choice is missing.
- Reproduce a deep link, rapid A to B to A switch, back navigation, unavailable combination and two cards on one page. Compare submitted ID, quantity, plan and resulting line against the visible selection. Confirm shared quick-add controls leave other cards unchanged. Use safe previews or fixtures for mutations.
