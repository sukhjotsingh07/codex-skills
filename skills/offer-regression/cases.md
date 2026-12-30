# Compare snapshots

Run Node from this skill directory with `node compare.mjs path/to/cases.json`. Run `node test.mjs` for synthetic self-tests. No network, tokens or dependencies are needed.

Use an array of expected and observed pairs. This synthetic example deliberately fails because the discount is missing.

```json
[{
  "expected":{"currency":"INR","lines":[{"id":"A","role":"paid","qty":2,"unit":5000}],"discount":1000,"total":9000},
  "observed":{"currency":"INR","lines":[{"id":"A","role":"paid","qty":2,"unit":5000}],"discount":0,"total":10000}
}]
```

All money uses integer minor units on the same merchandise basis. Use pre-discount selling prices, excluding shipping and separately added taxes. Count each discount once, including gift reductions. A zero-priced gift already has zero value so do not deduct its value again. Use a string variant ID and role paid or gift. Use optional string option for a sanitized plan or bundle identifier. Do not include personal details. Equal lines combine by ID, role, option and unit price.

Failures list one-based case number, field or line key, expected and observed values or a consistency error. Exit codes are 0 for a match, 1 for mismatch or invalid snapshot, 2 for unreadable or empty input. Check per-line discount allocation separately. This tool compares supplied data and cannot verify the store or calculate campaign eligibility.
