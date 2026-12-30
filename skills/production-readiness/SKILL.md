---
name: production-readiness
description: Review release configuration and build reproducibility before deployment or repository cleanup. Use for localhost dependencies, tracked build artifacts and environment drift.
---

# Release checks

Trace browser and server endpoints separately. Identify which values are compiled into assets and which are read at runtime. Keep secrets out of client variables. Verify same-origin routing or the configured external origin using a production build and harmless request when available.

Inspect tracked paths separately from ignore rules. Before untracking generated dependencies, check package manifests, lockfile consistency, private patches and any vendored runtime requirements. Keep local files intact. Test a clean install in isolation when possible.

Check start scripts, missing configuration behavior, static asset paths and service health. Report blockers, untested integrations and the rollback point. A release review alone does not authorize deploying or changing live settings.
