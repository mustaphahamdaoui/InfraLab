# Homelab

A personal infrastructure project built around a physical Ubuntu server. My goal is to host an application on my own infrastructure and learn how to deploy, operate, troubleshoot and improve it.

![Physical server](docs/evidence/Server.jpg)

## Infrastructure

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

The existing lab was last documented in October 2026. It includes a local Nginx site, HTTPS using a self-signed certificate, SSH access, firewall rules and a Bash health-check script. I have not yet revalidated the running setup.

## Project status

| Component | Status |
| --- | --- |
| Physical server and local network | Previously set up; revalidation pending |
| HTTP/HTTPS test site | Previously tested; revalidation pending |
| Health-check script | Previous prototype; revalidation pending |
| Application and database | Planned |
| Repeatable deployment, monitoring and backups | Planned |

## Technical work

- [Infrastructure and configuration details](docs/INFRASTRUCTURE.md)
- [Nginx configuration](nginx/infralab.conf)
- [Health-check script](scripts/health-check.sh)
- [Troubleshooting exercises](drills/)
- [Earlier experiments and evidence](docs/Learning/)

The earlier records include firewall connectivity problems, a redirect loop, a port conflict and service health-check tests. Some faults were deliberately injected for training; the records describe the assistance used.

## Next milestone

Revalidate network connectivity and the existing services, then deploy a small application with persistent data on the same server. The [project plan](ROADMAP.md) describes how the infrastructure will develop from there.

I'm a computer science bachelor's student in Brussels, preparing for an IT internship in February 2028. This is a learning environment, not a production service. AI is used for learning support and documentation; technical results are only reported when supported by lab evidence.
