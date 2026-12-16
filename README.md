# Homelab

I'm a computer science student in Brussels. I use a spare PC running Ubuntu Server to learn how to host an application and look after the server and network it runs on.

## Setup

```mermaid
flowchart LR
    W[Windows PC] --- R[FRITZ!Box / LAN]
    R --- U[Ubuntu Server]
    U --- N[Nginx / HTTPS]
    N --- H[Static test page]
```

[Lab setup and server photo](docs/setup.md)

## What I've worked on

| Area | Work |
| --- | --- |
| [Networking](networking/README.md) | DHCP reservation, routing, firewall rules and connection tests |
| [Linux](linux/README.md) | SSH, file permissions, services and logs |
| [Web hosting](services/nginx/README.md) | Nginx, local hostname, HTTPS and redirects |
| [Operations](operations/README.md) | Bash health checks, scheduled tasks and backup tests |

## Troubleshooting

- [Ping worked in only one direction](networking/icmp-firewall.md)
- [A service could not bind to its port](linux/port-conflict.md)
- [HTTP and HTTPS redirect loop](services/nginx/redirect-loop.md)

These reports describe experiments from October 2026 on my home lab. Some were guided exercises; the reports explain the help I received and what I could verify.

## Next steps

I'm reviewing the network setup and practising packet analysis before continuing with Linux. My next deployment goal is a small web application with a database on the same server.

[Project plan](docs/project-plan.md)

This is a local student project, not a production service. I use AI for learning and documentation support. I don't claim generated exercises or unverified results as independent work.
