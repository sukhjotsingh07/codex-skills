---
name: ui-design-review
description: Review a screen, screenshot or working UI for visual hierarchy, responsive layout, readability and interaction states. Use for design critique or comparison with a reference.
---

# UI design review

Identify the primary action and what a visitor needs to understand before taking it. Compare the supplied reference and implementation at matching sizes and states. For a screenshot alone, separate visible defects from hypotheses about CSS or interaction.

Follow the reading order from heading to action. Inspect alignment, spacing, wrapping, contrast, image crops and hierarchy. Check what happens when labels grow, prices change or content is missing. For sticky elements, inspect the first and last reachable content after scrolling. Check focus visibility and keyboard access when interactive controls are available.

For a live preview, compare narrow mobile, tablet and desktop layouts. Resize across the first failing breakpoint to isolate the collision. For example, a countdown may cover the title only while both share a row. Check available width before suggesting a smaller font.

Lead with the most consequential issue. Give the screen or state, visible evidence, effect on the user, smallest useful change and a way to retest. Separate optional polish. Keep critique-only requests read-only.

When reviewing a form or drawer, follow a keyboard user from the opener through validation and dismissal. Check whether focus remains visible, errors identify the affected field and closing returns focus to a sensible control. A screenshot alone cannot confirm these behaviors.

## Responsive review

Start with the reported viewport and content. Sweep width continuously where possible, then inspect just below, at and above the first layout change. Compare the same component in a narrow drawer and a full page. Check for clipped focus rings, jumping controls and unintended horizontal scroll. Distinguish intentional scrollable rails from page overflow.

Repeat with enlarged text, delayed fonts and the on-screen keyboard where relevant. For a sticky checkout bar, verify the last item can scroll fully above it and the active input stays visible. Record the failing dimensions, state and actual device or emulation used.
