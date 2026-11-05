# Week 4 — Network Diagnostics, Backup & Monitoring

**Environment:** Ubuntu Server · Windows PowerShell · Nginx · Bash · Cron

Practical troubleshooting and reliability work on my existing [InfraLab homelab](https://github.com/mustaphahamdaoui/InfraLab).

- **Network diagnosis:** Distinguished Windows `hosts` resolution from DNS, checked TCP/443 with `Test-NetConnection`, and investigated TLS certificate trust using `curl -v` and `--cacert`. Recovered from a deliberately incorrect `hosts` entry.
- **Routing:** Examined direct LAN versus default-gateway traffic using `arp -a`, `tracert -d`, `ip -4 route`, and `ip route get`; practiced `/25` and `/26` subnetting.
- **Backup & recovery:** Copied Nginx configuration and website files using `cp -a`, compared directories with `diff -qr`, and restored an **isolated test copy**. Also inspected system storage and logs.
- **Monitoring:** Validated HTTP `301` → HTTPS `200`, tested a five-check Bash health script under normal and failure conditions, and scheduled checks every **15 minutes** with Cron. Confirmed execution in `journalctl`.

**Outcome:** Evidence-based network diagnosis, tested recovery in an isolated environment, and automated health-check logging.

<details>
<summary>Selected terminal evidence (IP addresses redacted)</summary>

**Routing — `ip route get`**

![Routing investigation with IP addresses hidden](../assets/week-04/routing-redacted.png)

**Backup — `cp -a`**

![Nginx configuration and site backup](../assets/week-04/backup.png)

**Monitoring — healthy output and Cron execution**

![Healthy Bash checks and scheduled Cron execution](../assets/week-04/monitoring-cron.png)

</details>
