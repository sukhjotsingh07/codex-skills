---
name: liquid-glass-design
description: Build, match or debug Liquid Glass and frosted glass interfaces, including translucent sticky headers, displacement maps, magnifying swatch lenses, reflective controls and expanding drawers. Use for glass-specific material, motion or performance work. Skip ordinary copy, sizing and cart logic changes.
---

# Liquid Glass Design

## Read the reference

For a visual audit, report findings without changing the interface. For implementation, identify the requested surface and its nearest working equivalent. Compare them at the same size, scroll position and interaction state. When a reference is static, distinguish visible material details from inferred motion.

Trace the active styles, scroll container, stacking contexts, clipping ancestors and scripts that own the transition. Record the existing tint, blur, rim, shadow, geometry and motion timing. Reuse shared tokens and animation controllers. Keep changes local unless the user requests a system-wide redesign.

## Build the material

- Start with a legible fallback fill. Add translucency and backdrop blur over varied content. Check light photography, dark photography and a plain section before increasing blur. Adjust tint for contrast when a sticky surface leaves the hero.
- If nested controls lose their backdrop, inspect ancestor filters, masks and opacity. Try painting the parent frost on a separate pseudo-element behind its content. Keep labels, icons and focus rings crisp. Decorative layers must ignore pointer input.
- Separate the rim highlight from the outside shadow. Follow the same radius on both layers. For an unwanted white edge, isolate borders, inset shadows and masked pseudo-elements individually. Preserve the visible keyboard focus indicator.
- Use refraction only where the reference bends the backdrop. Keep the center readable and concentrate distortion near the perimeter. Retain a plain frosted fallback when displacement or backdrop filtering fails.

## Diagnose a lens

- For displacement effects, place a high-contrast grid behind the lens in a test view. Compare the plain backdrop, blur alone and refraction enabled. A straight center and bending edges distinguish a working rim from uniform blur. If the whole image shifts, check the neutral displacement value, channel selection and color space. If the rim clips, inspect the filter region and source padding before increasing blur.
- For a magnified copy, keep the original controls as the sole source of focus, selection and input. Render only the needed visuals in a clipped, inert layer hidden from assistive technology. Avoid duplicate form fields and IDs. Align the copy and original in the same coordinate system, accounting for track scroll and zoom around the lens center. Verify that the swatch under the lens is the one activated after horizontal scrolling.
- When several lenses share a page, scope SVG filter and mask IDs per instance. Resize one instance and verify the other stays aligned. Cache displacement maps by geometry and reuse them when animating strength.

## Coordinate interactions

- **Sticky header and drawer.** Measure the trigger in the active scroll container. Anchor the expansion to its current bounds and reverse from the current progress if interrupted. Keep focus, Escape, scroll locking and focus restoration tied to the real open state. Reacquire controls replaced by a cart refresh.
- **Swatch lens.** Position one highlight relative to the selected item and its scrolling track. Recalculate after resize, image load and section replacement. Leave clearance for the raised edge at both ends. Keep the selected option authoritative during rapid taps. Clear transition overlays on failure and browser back navigation.
- **Action bar.** Keep the existing submit and checkout handlers. Check pressed, pending, disabled and failed states. A tap may start visual feedback immediately. Confirm success from the actual response. Keep touch targets stable while the visible surface compresses.

When a breakpoint changes the interaction model, cross it without reloading and compare with a fresh load. On section replacement, cancel pending frames and detach old listeners and observers before rebinding. Verify that remounting twice leaves one active controller per surface and no stale overlay.

## Verify the result

Check mobile and desktop where supported. Compare resting, mid-transition and settled frames over different backgrounds. Reverse scroll midway, reopen a drawer quickly and try the first and last swatches. Check only states relevant to the edited component. Confirm a single interaction fires once.

If scrolling stutters, profile repaint area and simultaneous blur layers. Limit filtered regions, batch geometry reads before writes and stop idle animation loops. With reduced motion, skip elastic movement and keep final states usable without waiting for animation events.

Report the surfaces and viewports actually observed, any fallback tested and remaining gaps. Mark visual fidelity unverified when only markup or styles could be inspected.

## Material presets and device checks

Use these starting points only when no approved material exists. Define shared component variables for fill, blur and rim. Adapt the fill color and verify it over actual content.

| Preset | Starting fill opacity | Blur | Use |
| --- | --- | --- | --- |
| Subtle | 90% | 6px | dense controls or lower-cost mode |
| Medium | 78% | 12px | sticky navigation |
| Strong | 70% | 18px | one isolated hero lens |

Start opaque. Enhance only when the relevant backdrop filter is supported. With reduced transparency requested or forced colors active, remove displacement and blur, use opaque surfaces and keep borders and focus visible. Handle reduced motion independently. On slow devices remove continuous distortion first, then shrink the filtered area or use the opaque base. Recheck scroll and tap response.

Test physical iPhone Safari and Android Chrome when available. Scroll across contrasting content, collapse browser chrome, rotate and reopen the drawer. Verify safe-area padding, edge clipping, nested controls and contrast. Label emulation separately. Use the [local contrast check](../ui-design-review/SKILL.md) on foreground and composited background samples from the lowest-contrast states.
