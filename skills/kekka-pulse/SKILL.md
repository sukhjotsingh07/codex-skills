---
name: kekka-pulse
description: Develop or verify the KEKKA Pulse React dashboard in the Product Concerns workspace, including shared concern forms, cross-page navigation, the product catalog, and responsive light and dark themes.
---

Concerns has one sidebar entry. Cards are at /board and Table is at /board?view=table. Keep legacy /issue-hub links compatible and preserve the React/Vite frontend and PostgreSQL backend.

- For a concern form change, trace Board POST/PUT and Issue Hub workspace writes through backend/express-api.mjs. Defaults live in shared/concern-form.mjs. Verify an enabled custom field and a reaction tag save in Board, reopen in Issue Hub, and load back into Board. Verify disabled fields stay hidden and editing core Board fields preserves existing customer metadata.
- For navigation, check the destination URL, matching records, filter reset and browser Back. Switch Cards to Table and back with a product and status filter active. Verify a legacy Issue Hub link opens Table and a concern link opens only the destination editor or drawer.
- Products is the combined catalog and concern directory. Preserve bookmarked /products?detail=1 URLs, product search, open-only filtering, linked counts, and catalog permissions.
- Check amended layouts in both themes at desktop and narrow mobile widths. Match shared tokens in frontend/workspace.css and the shadow-root rules in frontend/workspace-ui/pulse.css. Keep the Overview 3D bars and accordion Board when changes do not target them.
- Run npm run build, npm test and npm run test:browser as applicable. Reuse the isolated PostgreSQL browser fixtures in frontend/browser/workflows.mjs for record mutations.
- Update this skill when verified workflows or project conventions materially change. Record specific regressions that warrant a repeatable check.
- For deep-link changes, verify stale concern IDs show recovery links in both views and clearing URL-sourced filters removes those parameters. Run Issue Hub checks after the initial fixture assertions because opening Issue Hub can seed the demo catalog.
- When Overview totals reflect a selected product, verify the Board links carry that product and the relevant open or closed filter. The browser suite checks the destination cards.
- Cards and Table share the Concerns heading and counts. Keep Table surfaces and action styling aligned with Cards using the inherited theme tokens. Verify both themes at 1440px and 390px when changing either toolbar.
- On narrow screens, keep the account link on its own navigation row with the name above the role. Check both lines are inside the link and that it opens Team access.
- Use shared/severity.mjs for Mild, Moderate, Severe and Critical across Cards, Table and Analytics. Keep stored severity authoritative over legacy priority. Check Critical survives the Board to workspace round trip and that an edit in Table appears on Cards.
