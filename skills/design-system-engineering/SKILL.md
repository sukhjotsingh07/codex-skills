---
name: design-system-engineering
description: Build or evolve shared design tokens, themed component libraries and reusable UI primitives across products. Use ui-design-review for critique alone.
---

# Design system engineering

Compare existing components and at least two representative consumers where available. Identify shared behavior, brand constraints and intentional exceptions. Keep one-off layout decisions local.

Map raw palette and scale values to semantic roles and consume those roles in components. Trace each role through supported themes. Preserve public props, CSS variables and overrides during migration. Provide aliases or a migration path for breaking changes.

Choose native semantics first. Define variants and state transitions, including keyboard focus, disabled, loading and error behavior where applicable. Preserve accessible names when replacing text with icons.

Render a state matrix in the existing preview or test harness. Check long labels, narrow widths, zoom, contrast and keyboard operation across themes. Migrate a representative consumer and compare before and after. Check remaining imports before retiring old tokens.
