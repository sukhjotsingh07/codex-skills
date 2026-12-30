---
name: data-table-engineering
description: Implement searchable, sortable and paginated data tables or catalog lists backed by local data or an API.
---

# Lists and pagination

Decide where the complete dataset lives. Apply search and ordering before pagination. Use a stable tie-breaker, bound page size and validate parameters. Keep totals tied to the same filter. Preserve legacy clients when introducing a new response shape.

On query change reset the page, cancel stale requests and ignore obsolete results. Distinguish initial loading from appending. Keep existing rows visible during append and retry the failed page without skipping it. Deduplicate by stable identity. Advance offsets by the server page consumed, not the unique row count.

Track seen cursors per query. Treat a missing or repeated continuation cursor as an incomplete fetch. Keep selection independent from row positions. Test overlapping pages, late search results, empty final pages, equal sort values and retries after a failed append.
