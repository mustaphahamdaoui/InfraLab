# Homelab — Application Infrastructure

A physical Ubuntu server on my home network, built as an environment to host and operate applications. The first deployment was an Nginx test site over HTTPS. The next step is to revalidate the network and server, then deploy a web application with persistent data.

## Architecture

```mermaid
flowchart LR
    W[Windows client] --- LAN[Home LAN / FRITZ!Box]
    LAN --- U[Ubuntu Server]
    U --- N[Nginx / HTTPS]
    N --- H[Static test page]
    N -. planned .-> A[Application backend]
    A -. planned .-> D[Database]
```

[Physical setup and service details](docs/architecture.md) · [Server photo](docs/Server.jpg)

## Technical portfolio

| Area | Documented work |
| --- | --- |
| [Networking](networking/README.md) | DHCP reservation, routing, ICMP and TCP connectivity, client-scoped firewall rules |
| [Linux administration](linux/README.md) | SSH, permissions, systemd, logs, storage and process diagnostics |
| [Web services](nginx/README.md) | Nginx virtual host, HTTPS, certificate verification and redirects |
| [Operations](operations/README.md) | Bash health checks, scheduled execution, backup and isolated restore |
| [Troubleshooting](incidents/README.md) | Connectivity failures, redirect loop and service port conflict |

The linked work comes from October 2026 lab records and is pending revalidation. Injected failures and guided investigations are identified in the reports. No application backend, database or production deployment is claimed yet.

## Current milestone

**Networking:** establish a fresh network baseline, capture traffic between the client and server, and verify service reachability. New practical results will be added to [networking/](networking/README.md).

[Project milestones](ROADMAP.md)

Computer science bachelor's student in Brussels, preparing for an IT internship in February 2028.
