# Homelab

A physical Ubuntu server for hosting applications and learning how to operate the infrastructure behind them. The last documented setup was a local test site; a full application and database are planned.

## Technical work

| Area | Work documented so far |
| --- | --- |
| [Networking](networking/README.md) | DHCP reservation, routing checks, firewall diagnosis, TCP and TLS tests |
| [Linux](docs/Learning/Week2.md) | SSH, permissions, systemd services, logs and port-conflict investigation |
| [Web services](nginx/infralab.conf) | Nginx site, HTTP-to-HTTPS redirect and self-signed TLS |
| [Health checks](scripts/health-check.sh) | Bash prototype for service and HTTPS checks |
| [Backup and recovery](docs/Learning/Week4.md) | Configuration backup and isolated restore test |

These are historical lab results from October 2026; the current running configuration has not yet been revalidated. Some troubleshooting exercises were guided or used injected faults, as noted in the linked reports.

## Architecture

```text
             Internet
                |
             FRITZ!Box
                |
             Home LAN
             /      \
        Windows    Ubuntu Server
                   SSH / UFW
                   Nginx
                   Static test page
```

[Infrastructure details](docs/INFRASTRUCTURE.md) · [Physical server photo](docs/evidence/Server.jpg)

## Current milestone: networking

Revalidate the network and service baseline, analyse real traffic, and document useful findings in [networking/](networking/README.md). Then consolidate Linux administration and deploy an application with persistent data.

[Project plan](ROADMAP.md) · [Previous learning records](docs/Learning/) · [Troubleshooting drills](drills/)

## About

Computer science bachelor's student in Brussels, preparing for an IT internship in February 2028. This is a local learning environment, not production infrastructure. AI is used for learning support and documentation; technical results are based on lab evidence.
