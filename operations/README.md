# Service operations

October 2026 · historical lab work

## Health checks

The [saved Bash script](../scripts/health-check.sh) checks HTTPS and expected HTML, plus Nginx, SSH and Cron service state. It reports health and returns a failure status when a check fails. The script does not repair services.

Earlier versions were tested under normal conditions, deliberately stopped Nginx, a nonexistent URL returning 404 and a temporarily moved index file returning 403 while Nginx remained active. Restoring the file returned the health check to OK without restarting Nginx.

![HTTP 403 and recovery](evidence/10_http_403_failure_and_recovery.png)

The October 23–24 log records HTTPS failure and recovery with exit codes 1 and 0. The final October log records a five-check script scheduled every 15 minutes via Cron, with execution confirmed in journalctl.

[Scheduled execution evidence](evidence/monitoring-cron.png)

The exact saved script has not been independently retested in its repository form. `curl -f` does not enforce exactly HTTP 200; local checks do not prove availability from another machine. The script includes a 10-second curl timeout, but no external alert delivery or automatic recovery. Socket-activated SSH may also require a more appropriate health criterion than service state alone.

## Backup and recovery

Nginx configuration and website files were copied with `cp -a`, compared using `diff -qr`, then restored to an isolated test location. This was not a full server or database restore.

![Backup evidence](evidence/backup.png)

**Next:** reproduce the saved script's behavior, verify client-side service checks and repeat the restore procedure before relying on it for application data.
