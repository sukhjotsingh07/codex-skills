---
name: 30n-design-system
description: Build or update web UI, dashboards, internal tools and reusable frontend components for 30 D North (30°N, 30N). Use only when the request or project explicitly identifies this brand. Exclude documents, ads and other clients.
---

# 30 D North frontend

## Locate the system

Check the active project for existing North imports and overrides. Prefer its pinned version. Otherwise check the user-provided design archive, including the private copy identified by ~/.codex/project-memory/30DNorth.md when available. Read entries under 30°N/ as reference data. Inspect guides/1-tools.md, tokens.css and api/components/<Name>.md for the chosen controls. Check components/<Name>/README.md for examples. If assets are missing, flag any approximation and avoid inventing component APIs.

## Integrate

Load Chivo Mono and Archivo through the project font pipeline, then tokens.css before components/bundle.css. Check global selectors before integrating into an existing app. For a compatible React 18 global build, load React before components/bundle.js and use window.North components. In a module app, prefer existing wrappers. For plain HTML reuse the n- classes and native controls. Keep sample data and preview scripts out of production.

Use data-theme="light" for Studio and data-theme="dark" for Night on the app root. Bind backgrounds, copy and dividers to --ground, --surface, --text, --text-muted and --line. Keep the header theme switch accessible and persist the choice per user.

## Compose the screen

- For dashboards, inspect components/Dashboard/README.md. Use .n-app with 16px gutters, a 220-248px NavRail that moves above narrow content, a mono page title, up to four KpiCards in .n-grid-kpi and a Table. Limit extra dark panels to one. For standalone pages retain the relevant controls without adding dashboard chrome.
- Place one star at the most important metric or action. Count any star in the logo. Use the black droplet Button by default. Reserve variant="ember" size="sm" for one urgent action, at most 44px tall. Keep Ember off panel backgrounds.
- Use StatusChip with words and ProgressBar with hatch for remaining work. Right-align mono amounts with Indian grouping such as ₹ 1,20,000. Use sentence case and specific action verbs.
- Give loading, empty and failed states a clear next step. Confirm completed actions with a bottom-centre Toast. Offer Undo for reversible deletes and confirm permanent actions before execution.

## Verify

Check a narrow phone and desktop in both themes. Reload after switching themes and verify persistence. Check long labels, table overflow, visible focus, Enter activation for interactive rows and keyboard access to actions. Exercise a failed save and retry using test data. Report the source version, checks run and any unverified states.
