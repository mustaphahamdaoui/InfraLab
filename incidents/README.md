# Troubleshooting cases

Selected October 2026 lab investigations. These are not production incidents. The reports distinguish real configuration problems, controlled fault injections, guidance and missing verification.

| Case | Recorded outcome |
| --- | --- |
| [One-way ping](icmp-firewall.md) | Four replies after correcting firewall rule scope |
| [HTTP/HTTPS redirect loop](redirect-loop.md) | Competing redirects identified and removed; final capture missing |
| [TCP port conflict](port-conflict.md) | Listener identified and service recovered with some guidance |
| [Unreadable web page](unreadable-page.md) | Permissions cause not independently located |

New incidents will be recorded here after practical investigation: symptom, tests, root cause, change and verification. Include what did not work and what assistance was used.

Original AI-generated drills remain in [drills/](../drills/README.md); inspect before use and do not run on the active server during the networking restart.
