---
name: deployment-devops
description: Implement CI/CD pipelines, environment provisioning, staged releases, deployment health checks and rollback. Use production-readiness for a preflight review alone.
---

# Deployment and operations

Trace the path from commit to running service. Confirm provider, target environment, branch, artifact identifier and current healthy revision. Distinguish preparing configuration from an authorized rollout. Verify current provider syntax when changing workflows.

Build from the lockfile, test once and promote the same immutable artifact. Scope credentials per job, keep secrets out of logs and prevent concurrent promotions to the same target. Keep untrusted pull requests isolated from deployment credentials.

Validate workflow syntax and inspect the infrastructure plan for replacements or data loss. Check migration compatibility with both revisions. Define a rollback threshold using existing service objectives and record the recovery command before rollout.

After an authorized release, verify revision, readiness, a representative request and error rates. If checks fail, halt promotion and follow the authorized recovery plan. Confirm recovery with the same checks. Flag irreversible schema changes separately from application rollback.
