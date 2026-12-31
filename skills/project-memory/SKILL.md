---
name: project-memory
description: Recover prior project decisions when resuming work, or record an approved project preference or verified fix for later tasks. Use for requests like "is project mein yaad rakhna" or "last time kya decide hua tha".
---

# Project memory

Identify the working root, project and active variant before reusing a decision. A backup clone, a live storefront and a development copy can have different constraints.

Read the applicable instructions and the project's own decision notes first. Check the relevant implementation or history when a note could be stale. Distinguish a user decision from a suggestion, inferred preference or unverified explanation. If asked only to recall, report what the evidence supports and leave files alone.

For durable project-specific learning, use the existing local decision store. If none exists, use a private note outside the checkout at ~/.codex/project-memory/<key>.md. Derive the key as the full SHA-256 hex digest of the canonical absolute project root in UTF-8 without a trailing slash or newline. Normalize separators to / and lowercase on Windows. Use the same lookup on resume. Never put the note in a theme, deployable folder or shared skills repository.

Keep one entry per decision. Include the affected component or variant, the decision, why it applies, and a relative evidence path or repeatable check. Replace obsolete guidance after a confirmed change. If a user reverts an experiment, retire only decisions introduced by that experiment. Keep unrelated approvals and avoid promoting a temporary choice to a standing preference. Omit chat transcripts, personal data, secrets and temporary machine state. If local storage is unavailable, say what could not be saved.

Example: A merchant approved a fixed banner height on one collection. Preserve that collection's setting and check the crop at narrow widths. Other collections keep their own settings.

For approved UI decisions, record the component, applicable template or variant, viewport range, approved behavior, evidence and one regression check. Separate what the user explicitly approved from visual details inferred from a screenshot. Keep unapproved alternatives out of standing guidance. Recheck current brand tokens and scope before reuse. A mobile drawer decision does not automatically apply to desktop or another store.
