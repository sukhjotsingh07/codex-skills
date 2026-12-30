---
name: tdd
description: Build a feature or regression fix test-first when the user requests TDD, a failing test first or red-green-refactor.
license: MIT
---

# Tdd

Choose one observable example from the acceptance criteria. Locate the closest existing test and run it to confirm the harness works. Exercise the public interface. Substitute only external boundaries such as a payment service or clock.

Write one failing assertion. Confirm it fails for the missing behavior, correcting unrelated setup failures first. Make the smallest implementation that passes, then clean up while green. Repeat one behavior at a time. For a quantity threshold, test just below it, the boundary and removal back below it.

Run the focused and relevant neighboring suites. Record the failing and passing observations. If execution is unavailable, identify the unverified step.

Inspired by [upstream guidance](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/tdd). Local adaptation. See LICENSE.
