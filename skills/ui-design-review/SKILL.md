---
name: ui-design-review
description: Review a screen, screenshot or working UI for visual hierarchy, responsive layout, readability and interaction states. Use during frontend implementation, design critique or comparison with a reference.
---

# UI design review

Identify the primary action and what a visitor needs to understand before taking it. Compare the supplied reference and implementation at matching sizes and states. For a screenshot alone, separate visible defects from hypotheses about CSS or interaction.

Follow the reading order from heading to action. Inspect alignment, spacing, wrapping, contrast, image crops and hierarchy. Check what happens when labels grow, prices change or content is missing. For sticky elements, inspect the first and last reachable content after scrolling. Check focus visibility and keyboard access when interactive controls are available.

For a live preview, compare narrow mobile, tablet and desktop layouts. Resize across the first failing breakpoint to isolate the collision. For example, a countdown may cover the title only while both share a row. Check available width before suggesting a smaller font.

Lead with the most consequential issue. Give the screen or state, visible evidence, effect on the user, smallest useful change and a way to retest. Separate optional polish. Keep critique-only requests read-only.

When reviewing a form or drawer, follow a keyboard user from the opener through validation and dismissal. Check whether focus remains visible, errors identify the affected field and closing returns focus to a sensible control. A screenshot alone cannot confirm these behaviors.

## During implementation

Choose a clear first focal point and reading order from the user's task and existing brand. Compare the rendered screen with its reference or a neighboring screen. Inspect typography, grouping, image crop, whitespace and action prominence at actual size. If competing elements distract from the main task, refine them and inspect the same state again.

Test the primary interaction with realistic content. Inspect the resulting error and recovery states where applicable. Check both page overflow and component bounds. A flex child can shrink despite a declared width, and clipped content can disappear without a page scrollbar. Reproduce the issue before changing constraints, then recheck the failing width and an unaffected layout. A sample fixture verifies only the fixture.

## Responsive review

Start with the reported viewport and content. Sweep width continuously where possible, then inspect just below, at and above the first layout change. Compare the same component in a narrow drawer and a full page. Check for clipped focus rings, jumping controls and unintended horizontal scroll. Distinguish intentional scrollable rails from page overflow.

Repeat with enlarged text, delayed fonts and the on-screen keyboard where relevant. For a sticky checkout bar, verify the last item can scroll fully above it and the active input stays visible. Record the failing dimensions, state and actual device or emulation used.

## Reproducible visual checks

Use Python 3 with Pillow for [visual_check.py](visual_check.py). Run locally from this skill folder. Keep screenshots out of the skills repo. Match viewport, pixel ratio, zoom, fonts, scroll, fixture data and animation state. Freeze clocks or isolate dynamic content in the test fixture. Capture unchanged controls as well as the intended edit.

- Run `python visual_check.py diff before.png after.png --threshold 8` on opaque screenshots. The threshold is the maximum ignored channel difference from 0 to 255. Output gives changed pixels, percentage and bounding box in image pixels with exclusive right and bottom edges. Inspect changed regions visually. A difference can be intentional.
- Run `python visual_check.py contrast "#222222" "#ffffff" --minimum 4.5` for opaque sRGB samples. Use the applicable threshold for the element. Sample solid text interiors and the background behind them with text temporarily hidden. For glass, repeat over bright, dark and busy content. One pair cannot establish page-wide accessibility.
- Exit 0 means identical within tolerance or ratio met, 1 means changed pixels or insufficient contrast, 2 means invalid input. Never silently resize mismatched screenshots.
