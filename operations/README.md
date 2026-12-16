# Operations

October 2026 — previous lab results.

## Health checks

I worked on a Bash script to check HTTPS, page content and the state of Nginx, SSH and Cron. I tested earlier versions by stopping Nginx, requesting a missing URL and temporarily moving the index file. In the last test Nginx stayed active but HTTPS returned 403. Restoring the file returned the check to OK without restarting Nginx.

I scheduled a five-check script every 15 minutes using Cron and checked its execution in journalctl.

[Saved Bash script](health-check.sh)

The exact saved version still needs retesting. Local checks do not prove Windows can reach the site; curl -f does not require exactly HTTP 200. The script reports problems but does not repair services or send alerts.

## Backup

I copied Nginx configuration and website files using cp -a, compared the copies with diff -qr and restored them to an isolated test location. This was a file restore, not a full server or database recovery.

![Backup test](evidence/backup-test.png)

[Operations evidence](evidence/)

Next I want to repeat these checks with an application running.
