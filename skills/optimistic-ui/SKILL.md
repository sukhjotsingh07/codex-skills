---
name: optimistic-ui
description: Implement instant feedback for editable lists, carts and forms where the server may reject or delay a mutation. Use for optimistic updates, rollback and pending-state bugs.
---

# Optimistic updates

Identify the confirmed state, speculative change and actions that consume the result. Keep pending state above any row that might disappear. Lock dependent actions such as checkout until the write and any recovery read settle. Allow unrelated actions only when their results cannot invalidate each other.

Choose serialization for dependent edits or track operation IDs and reconcile only the latest relevant response. Roll back the affected patch or fetch authoritative state without overwriting newer edits. If recovery fails, surface retry and avoid presenting an unconfirmed total as final.

Exercise rapid taps, deletion of the final row, a rejected write followed by slow recovery and an out-of-order success. Assert both visible state and whether downstream actions actually fired.
