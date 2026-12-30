---
name: shopify-review-csv
description: Prepare, clean, merge or validate product review CSVs for Shopify review apps, including product mapping and duplicate checks.
---

# Review imports

Identify the destination app from the supplied sample or headers. If the schema is unknown, label the result as a working export until the destination format is verified.

- Map review IDs and product identifiers to the correct source product. Check that each handle matches the reviewed product before remapping. Keep uncertain matches in a separate exception list.
- Keep genuine review text, authorship, dates, ratings and verification status traceable to the source. Flag missing emails or dates. Never invent customer identities or reassign reviews from unrelated products. Keep explicitly requested synthetic test fixtures separate from real imports.
- Detect duplicate review IDs first. When IDs are absent, compare product, reviewer, date and normalized text and flag ambiguous collisions. Preserve distinct reviews with similar wording.
- Preserve multiline bodies, commas, Unicode, column order and the target rating scale. Reopen the export and reconcile source rows against exported, excluded and unresolved rows. Summarize counts per handle without exposing reviewer emails.
- A request for a CSV ends at file delivery. For authorized imports, check prior imports and reconcile accepted and rejected records before retrying.
