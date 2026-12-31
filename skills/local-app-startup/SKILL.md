---
name: local-app-startup
description: Diagnose a desktop app that opens an older build, troubleshoot local startup failures, determine required .env keys, or find the working local URL for a frontend and its backend.
---

# Local app startup

Locate the actual application root and use the repository's package manager, scripts and runtime version. In multi-service projects, trace which process serves the UI, which handles API calls and which dependencies each needs.

- Reproduce the first failure and distinguish missing configuration, an unavailable service, a port collision and a frontend pointed at the wrong backend. Check whether an existing process already serves the intended application before starting another instance.
- Build the environment key list from config validation, runtime reads, example files and startup scripts. Separate required keys from optional integrations and build-time settings. Report only key names, purpose, where to obtain values and whether present. Preserve existing local values.
- For a failed connection, compare the configured host, port and route to the actual listener. Verify the app page and a relevant read-only backend response where available. If a dependency is missing, identify the specific setup step and which functionality is affected.
- Give the user the verified local link, working directory and repeatable startup command. Distinguish a running process from a usable end-to-end application.

## Desktop updates

When an update looks unchanged, compare the shortcut target, running process path and launch time with the candidate build. Check file hashes when names or version labels are ambiguous. A single-instance app may redirect a new launch to the old process.

Test the candidate separately and preserve a verified working backup before replacement or cleanup. On Windows, check Code Integrity and crash events for the exact file and launch time. Leave security controls enabled. Verify the installed app after a normal restart and exercise the changed interaction. Report browser preview, compiled build and live results separately when they differ.
