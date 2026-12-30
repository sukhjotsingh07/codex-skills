---
name: storefront-polish
description: Implement a polished storefront UI across product cards, detail pages, bundles and cart surfaces when the user asks for premium design, micro-interactions or a visual upgrade. Use ui-design-review for critique alone.
---

# Storefront polish

Start from the actual brand assets, approved reference and neighboring components. Identify the type scale, spacing rhythm, image treatment and one visual priority per screen. Keep existing merchant controls and scope changes to the requested surface. For a theme edit, follow shopify-theme-edit for implementation.

Build a representative row before applying it across the collection. Pair the shortest card with a long product name, a sale price, a missing image and a sold-out state. Align media, price baselines and actions without truncating essential qualifiers. Use a consistent crop with product-specific focal points. Avoid decorative badges that compete with the price or primary action.

Review the same sequence on a narrow phone and a wide screen. Capture before and after at the same scroll position when possible. Check focus, large text, long currency strings and a delayed image. Inspect the handoff between surfaces for changes in selected item, price or wording. Report any state that could not be rendered.

## Visual hierarchy and micro-interactions

For a premium redesign, choose one brand-specific detail to carry through the journey, such as editorial typography or a consistent product crop. Use spacing to group the price with its qualifier and separate competing choices. Compare the screen at thumbnail size to check what stands out first. Keep secondary actions easy to find.

For an add button, map idle, pressed, pending, confirmed and failed states. Give immediate press feedback, reserve space for the label and announce the result once. Confirm success from the actual cart response. If a drawer opens, move focus inside and restore it on close. Cancel stale timers on repeated actions. Business state must settle even if animation is interrupted or disabled.

For a theme match, compare the reference and edited control at the same viewport, zoom and state. Inspect the complete sticky area with the longest selection. Check that the test harness allows theme fonts, icons and styles. Verify the rendered font and visible icon, then compare two distinct animation frames with motion enabled. A CSS animation name alone cannot prove the effect is visible. If assets fail, report the missing evidence.

Use the existing motion scale. Prefer opacity and transforms on non-layout elements. Test rapid open-close-open, touch without hover, keyboard activation and reduced motion. Keep the final state legible without movement. A sticky action must leave room for the final product and any open selector.
