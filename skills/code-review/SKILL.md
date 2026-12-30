---
name: code-review
description: Review a PR, branch, commit range or working changes for regressions and alignment with requirements and repository conventions.
license: MIT
---

# Code Review

Resolve the requested base and head to commits. For branch comparisons check the merge base. For local work include staged, unstaged and relevant new files. State any scope gaps.

Trace the changed behavior against the request and affected callers. Compare the same trigger on the base revision when attribution is unclear. Separate pre-existing defects from regressions and identify any new path that exposes an older bug. Then compare with applicable project instructions and test conventions. Separate documented constraints from stylistic preferences. If a spec is missing, avoid treating assumptions as requirements.

Report actionable issues by impact with file and line, triggering input, observable consequence and suggested regression test. Consolidate symptoms with the same cause. If none are confirmed, say what remains untested. Keep reviews read-only unless edits or posting were requested.

Inspired by [upstream guidance](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/code-review). Local adaptation. See LICENSE.
