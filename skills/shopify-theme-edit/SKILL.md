---
name: shopify-theme-edit
description: Make scoped Shopify Liquid theme edits for specific templates, sections, headers, product layouts, sliders, or responsive behavior.
---

# Shopify Theme Edit

Resolve the store, local theme copy, and affected page or template before editing. Distinguish a request to inspect or compare the live view from a request to change code. When a workspace has live and development copies, follow the user's named target and verify the folder before editing.

- Trace template JSON to the active section, snippets, and assets. Check which other templates use shared code. Keep page-specific behavior scoped to the requested template, section instance, or existing component hook.
- For responsive regressions, compare affected and reference pages at a real mobile viewport. For headers, check initial, scrolled, and menu-open states if relevant. Inspect the active style and scroll logic before adjusting CSS.
- For responsive fixes, locate the first overflowing ancestor. Inspect intrinsic grid tracks, flex minimum sizes and unbreakable content. Prefer natural wrapping and flexible sizing over device-specific offsets. For a timer sharing a heading row, reserve room for the widest digits and allow a second row before overlap. Avoid hiding essential text or masking overflow at page level. Recheck both sides of the layout change and a second section instance.
- For image cropping, compare source and container ratios at mobile, desktop and wide viewport sizes. Check viewport caps, fixed heights, object-fit and positioning overrides. Prefer existing adaptive height settings and verify that shared section styles respect them on the target template. When height must stay fixed, preserve the existing height settings and check how leftover space is filled with contain. Re-read generated JSON after editor sync.
- When adapting a theme button, inspect a working equivalent first. Trace its wrapper, label, icon, pseudo-elements, shared styles and event bindings. Reuse its presentation while preserving the intended checkout handler. Check that one tap generates one request, especially when theme classes also trigger delegated events.
- Confirm which asset the layout actually loads, including minified bundles and template-specific overrides. Check the served CSS after sync. A matching source filename alone does not establish that the rule runs.
- For responsive purchase controls, trace the rendered submit action separately from the payment widget. Check the resolved translation, icon stroke or fill, and loading state at both breakpoints. Compare outer button and wrapper widths, padding and flex basis before changing sizing. Preserve unrelated typography, hover and checkout behavior.
- For sliders and video, reuse the theme's current component and verify relevant touch, drag, and playback controls. Scope selectors and initialization to each section instance. Account for section reloads in the theme editor if the component initializes through JavaScript.
- Check the diff and validate the changed path and a relevant unaffected template. Report which checks ran locally and which ran in a storefront preview.
- End with the exact theme-relative files needed to deploy. Treat publishing and remote theme changes as separately authorized actions.


## Reference-led storefront design

Translate a reference into the customer decision, visual hierarchy and interaction states. Preserve the store's typography, colors, radii and photography. Apply later user corrections over the original reference. Keep approved details intact during focused edits.

For Get Kekka Raze pack offers, preserve the light grey selector with a sliding white selection. When an optional add-on moves into a Buy Now popup, use the product photo and a plain-language paid and free quantity breakdown. Show the pack price, extra charge and combined total above the primary action. Reuse the animated Buy Now styling. Give Skip offer its own outlined button with the original total. Keep this treatment scoped to that offer.

For Ikahi offers, start with a compact benefit headline and a short sentence explaining what to add. Compare the current choice and offer in two aligned, fully tappable cards. Keep quantities, prices and actions on matching baselines. Give the offer one strong red action and the single-item path a clear secondary action. Use a savings line only when it adds information. Avoid duplicate labels, repeated prices and redundant confirmation screens.

For those Ikahi offers, prefer compact centered desktop dialogs and content-sized mobile sheets unless the user requests inline placement. Keep checkout visible while cart items scroll. In a fragrance picker, show segmented progress, allow repeated picks in one opening and place a circular remove icon on the photo border with a generous tap target.

For a shared component, identify at least one other caller before editing. Compare the same state before and after on both callers. For floating timers or badges, check the longest label against the heading at the narrowest supported width and after section reload.
