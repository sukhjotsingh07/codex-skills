---
name: shopify-catalog-export
description: Extract, audit, or reconcile Shopify product and variant data, image URLs, color swatches, metafields, and template assignments for CSV or Excel exports.
---

# Shopify Catalog Export

Identify the source, requested fields, filters, and row granularity. Use a supplied export, public storefront data, or a connected store the user authorized. Record coverage limits for fields that the source cannot expose.

- Match products and variants using stable IDs when available. For Shopify product CSVs, group by handle and preserve variant and image-only rows when editing an import file. Treat duplicates according to the output's row granularity.
- Keep a variant image distinct from a color swatch. Inspect the store's actual swatch source and metafield namespace and key. If only a product image is available, label it as such or flag the swatch as missing.
- Preserve product handles, option values, and template assignments as separate fields. If filters exist in an extractor and its CSV, apply the same selection to both.
- Include source URLs or identifiers for reconciliation. Spot-check representative rows, report gaps, and verify counts after filtering or merging.
- For an import-ready correction, preserve column names, quoting, and unrelated data. Review the proposed changes as a diff or a separate update list. Apply changes to the store only when authorized.
