# Fault-injection drills

These two scripts were generated with AI for October 2026 training on the local Nginx setup. They are retained for reproducibility, not presented as scripts I authored independently.

- [Permissions exercise](01-permissions-drill.sh) — see [investigation](../incidents/unreadable-page.md).
- [Redirect loop exercise](02-redirect-loop-drill.sh) — see [investigation](../incidents/redirect-loop.md).

Review the code and recovery procedure before execution. These scripts can change files and service configuration; use only in an isolated disposable test environment, not on the active server during the networking phase.
