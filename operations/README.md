# Operations

Previous lab work, October–early November 2026.

## Health checks

I worked on a Bash script that checks HTTPS, the expected page content, and the state of Nginx, SSH and Cron. I tested earlier versions by stopping Nginx and requesting a missing URL.

In another controlled test I temporarily moved the website's index file. Nginx remained active, but the HTTPS request returned HTTP 403. Restoring the file made the checks pass again without restarting Nginx.

![HTTP 403 and recovery recorded in the learning script](../docs/images/operations-failure-recovery.png)

*The earlier script returned exit code 1 during failure and 0 after recovery. An active process does not guarantee a working website.*

I scheduled a five-check script every 15 minutes using Cron and checked its execution in journalctl.

![Five successful checks and a Cron execution entry](../docs/images/operations-cron.png)

[Saved health-check script](health-check.sh)

The saved version needs retesting on the server. It checks locally rather than from Windows, and curl -f does not require exactly HTTP 200. It reports problems but does not send alerts or repair services.

## Backup and restore

I copied Nginx configuration and website files using cp -a, compared the copies with diff -qr and restored them to an isolated test location.

![Backup directory containing website and configuration copies](../docs/images/operations-backup.png)

*This screenshot records the copied files; the earlier lab notes record the comparison and isolated restore. It is not proof of a full server or database recovery.*

I will repeat the backup and health checks with the application running.
