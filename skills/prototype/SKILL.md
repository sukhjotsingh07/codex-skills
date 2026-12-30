---
name: prototype
description: Build a disposable UI or logic experiment when the user wants to compare ideas or test feasibility before committing to production changes.
license: MIT
---

# Prototype

Name the decision the experiment should inform. Isolate it in a scratch location outside deployable files. Use synthetic data and preserve existing work. Avoid production calls, dependency changes and publication of throwaway experiments.

For UI alternatives, use identical content, device sizes and action states. Change one important variable. For a logic question, model the transitions with a tiny runnable example including an invalid transition and a recovery path.

Run the experiment and show what changed, how to reproduce it and which question remains open. Keep mock behavior clearly labeled. Carry findings into production only when requested.

Inspired by [upstream guidance](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/prototype). Local adaptation. See LICENSE.
