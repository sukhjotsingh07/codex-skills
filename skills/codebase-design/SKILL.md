---
name: codebase-design
description: Evaluate module boundaries and propose refactors when callers repeat logic, interfaces leak internal details or changes span many files.
license: MIT
---

# Codebase Design

Trace one real operation from callers to data and side effects. Identify rules callers must coordinate and changes that repeatedly move together. Look for an existing boundary that could own those rules.

Compare the current API with a smaller alternative using two representative calls and a failure case. Consider coupling, migration cost and testability. For React, compare a growing set of mutually exclusive flags with explicit variants or composed children. Keep genuinely independent options independent.

Show how to preserve existing behavior with contract tests and incremental migration. Recommend leaving a small module alone when extraction only adds indirection. A design review alone does not authorize restructuring.

Inspired by [upstream guidance](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/codebase-design). Local adaptation. See LICENSE.
