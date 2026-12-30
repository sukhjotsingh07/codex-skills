---
name: shopify-theme-transfer
description: Prepare Shopify CLI pull or push commands, compare theme copies, or transfer selected theme files between local folders and Shopify themes.
---

# Shopify theme transfers

Identify the direction, store, theme ID, and local theme root. Distinguish a folder named live from the remote published theme. For command-only requests provide the exact command and stop. Verify version-specific flags against installed CLI help or official Shopify CLI documentation.

- For feature transfers, compare source and target files and trace related snippets, styles, scripts, schema settings and template references. Port only the relevant changes when the target has its own edits. Check that referenced metafields or dynamic sources exist on the destination where possible.
- Before pulling over local work, use an isolated comparison folder or preserve the affected edits. Before pushing, verify the remote destination and inspect the affected remote files for conflicting changes. Use explicit file filters for partial transfers and exclude unrelated settings and generated files.
- For remote writes, require authorization covering the destination and change. Check whether the destination is already published before uploading. A write to the active theme can affect shoppers immediately. For an unpublished destination, keep publication separate from upload. If a transfer partially fails, inspect which files landed before retrying.
- Report exact relative paths, destination, validation errors and whether the change is local, uploaded or published. Verify the affected page in the correct preview when available.
