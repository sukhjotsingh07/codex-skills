---
name: local-app-startup
description: Diagnose a local project that fails to start, determine required .env keys, or find the working local URL for a frontend and its backend.
---

# Local app startup

Locate the actual application root and use the repository's package manager, scripts and runtime version. In multi-service projects, trace which process serves the UI, which handles API calls and which dependencies each needs.

- Reproduce the first failure and distinguish missing configuration, an unavailable service, a port collision and a frontend pointed at the wrong backend. Check whether an existing process already serves the intended application before starting another instance.
- Build the environment key list from config validation, runtime reads, example files and startup scripts. Separate required keys from optional integrations and build-time settings. Report only key names, purpose, where to obtain values and whether present. Preserve existing local values.
- For a failed connection, compare the configured host, port and route to the actual listener. Verify the app page and a relevant read-only backend response where available. If a dependency is missing, identify the specific setup step and which functionality is affected.
- Give the user the verified local link, working directory and repeatable startup command. Distinguish a running process from a usable end-to-end application.
