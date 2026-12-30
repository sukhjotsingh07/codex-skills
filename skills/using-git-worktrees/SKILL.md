---
name: using-git-worktrees
description: Prepare a separate Git checkout when parallel changes need isolation or the user explicitly requests a worktree.
license: MIT
---

# Using Git Worktrees

Inspect the repository root, git worktree list --porcelain, status and intended base commit. Reuse an appropriate isolated checkout. Check whether the intended branch is already checked out elsewhere. Preserve uncommitted files and never force a branch switch.

For an authorized new checkout, use a fresh sibling directory or a verified ignored project directory. Create a new branch from the confirmed base with git worktree add -b NEW_BRANCH NEW_PATH BASE or attach an available existing branch without -b. Verify the new root, branch and HEAD before edits.

Check project setup and run safe baseline checks. Report pre-existing failures separately. Avoid copying secrets or running unreviewed setup hooks. Before requested cleanup, inspect untracked files and unmerged commits. Preserve dirty worktrees and never force removal.

Inspired by [upstream guidance](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/using-git-worktrees). Local adaptation. See LICENSE.
