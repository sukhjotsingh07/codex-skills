---
name: github-manager
description: Manage authorized GitHub publishing, backup clones, branch synchronization and repository visibility. Use for GitHub transfers or push tasks, including multiple accounts and separate backup folders.
---

# GitHub manager

Read the active publishing instructions. Resolve the source root, actual checkout, push URL, owner, current branch and intended destination. Verify the authenticated identity separately from the commit author. Redact credentials from URLs. For multiple accounts, prefer repository-scoped settings. A request to inspect status is read-only.

- Apply exclusions before staging, including embedded files in mixed projects. Check old commits that would become reachable on a first push. When history contains excluded material, stop that upload and use an authorized clean export if appropriate.
- Resolve symlinks and junctions before synchronizing copies. If both paths identify the same file, edit once and verify through both paths. With a separate backup clone, compare source, sanitized backup and remote tip. Port reviewed changes selectively without restoring redacted values. Preserve local-only work and alternate branches. A missing remote may mean missing access or deliberate removal. Do not automatically recreate it.
- Check staged and unstaged changes separately. Stage explicit paths or hunks and inspect the complete outgoing diff. Keep unrelated staged work out of the commit. Check for secrets, exports and generated files even in private repos.
- Verify visibility before the first push. If histories diverge, inspect both sides and preserve work. Avoid force pushes. Confirm the intended remote ref matches the local commit after pushing.
- For metadata changes, confirm the exact repository and requested field, then read back the resulting state. Report blocked operations and remaining local-only changes without exposing auth details.
