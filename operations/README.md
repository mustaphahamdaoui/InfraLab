# Operations

October 2026

## Health checks

I worked on a Bash script to check HTTPS, the expected page content and the state of Nginx, SSH and Cron.

[Saved script](health-check.sh)

I tested earlier versions by stopping Nginx, requesting a missing URL and temporarily moving the index file. In the last case Nginx stayed active but HTTPS returned 403. After restoring the file, the check returned to OK without restarting Nginx.

![HTTP failure and recovery](evidence/http-failure-recovery.png)

I also scheduled a five-check script every 15 minutes using Cron and checked its execution in journalctl.

[Scheduled check](evidence/cron-check.png)

The exact saved version still needs to be tested again. It checks locally, so it does not prove that the Windows client can reach the site. curl -f does not require exactly HTTP 200. It reports problems but does not repair services or send alerts.

## Backup

I copied the Nginx configuration and website files using cp -a, compared the copies with diff -qr and restored them to an isolated test location.

[Backup test](evidence/backup-test.png)

This was a file restore, not a full server or database recovery. I will repeat it before relying on backups for application data.
