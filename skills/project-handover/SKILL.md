---
name: project-handover
description: Prepare developer handover notes, setup guides or onboarding README updates for an existing project. Use when someone needs to run, maintain or take over the work.
---

# Project handover

Identify the audience and deliverable. Read existing documentation, lockfiles, runtime pins, package scripts, example configuration and entry points. Resolve conflicts against the active checkout. Preserve unrelated documentation and avoid a competing second setup guide.

Walk through the shortest route from checkout to a working screen. Include the working directory, prerequisites, actual package manager, configuration key names and purpose, dependency startup order, commands, expected result and one harmless smoke check. Separate optional services and production-only steps. Never include real credentials, user records or machine-specific paths.

For maintainers, map one representative action from UI to handler and storage. Point to the files that control it, useful tests and known limitations. Distinguish implemented features from plans. Confirm any attribution before claiming a person's contribution.

Verify commands in an isolated environment when available. Avoid production writes, destructive migrations and publishing. Mark untested steps and specific blockers. Check relative links, remove obsolete commands and leave the reader with the first useful troubleshooting check.
