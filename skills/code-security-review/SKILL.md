---
name: code-security-review
description: Perform a defensive review of application changes, configuration or staged files for accidental data exposure, unsafe permissions and missing safeguards before release or publication.
---

# Defensive code review

Scope the review to the requested code and deployment context. Start with the diff and follow affected data across browser, server, storage, logs and third-party integrations. Use local inspection and benign synthetic fixtures. Do not probe live systems or attempt to use discovered credentials.

Check the most relevant safeguards:
- Identify server-only values that could enter client bundles, sample configs, errors, logs, exports or repository history. Report paths and variable names without printing values.
- Verify that server handlers enforce the intended role and resource ownership. Check that session and cache keys keep accounts separate. Prefer existing framework protections and supported verification libraries.
- For sensitive writes, check input validation, authorization, retry handling and safe error responses. For file changes, inspect both tracked files and pending uploads. Ignore rules do not remove tracked data.

Prioritize confirmed exposures by impact and distinguish uncertain findings. Give the affected location, data at risk, minimal remediation and a safe regression check. If a credential may already have been published, advise rotation and flag affected history. Do not rotate credentials, rewrite history or deploy under a review-only request.
