# Homelab

I set up a spare PC running Ubuntu Server as a local web server. My first service was an Nginx test website over HTTPS. I'm building on that setup to host a small application and learn how to operate the network and server it depends on.

## Architecture

```mermaid
flowchart LR
    subgraph LAN["Home LAN · FRITZ!Box provides DHCP and gateway"]
        W["Windows PC"]
        subgraph HOST["Physical Ubuntu server · UFW firewall"]
            N["Nginx · Static website"]
            S["OpenSSH"]
        end
        W -->|"HTTP 80 / HTTPS 443"| N
        W -->|"SSH 22"| S
    end
```

Last documented in October 2026; I still need to retest the running setup. [Architecture and next deployment](docs/architecture.md)

## Project files

| Area | What I tested |
| --- | --- |
| [networking/](networking/README.md) | DHCP reservation, routing and client access; investigated a one-way ping problem |
| [server/](server/README.md) | Linux administration, Nginx configuration and HTTPS |
| [operations/](operations/README.md) | Service health checks and an isolated file restore |

## Next milestone

Recheck the network and service access, then deploy a web application with persistent data on the same server. The application and database are not implemented yet.

I'm a computer science student in Brussels. Some earlier lab exercises were guided; I use AI for learning and documentation support. The reports explain what I tested and what remains unverified.
