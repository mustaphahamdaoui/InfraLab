# Homelab

I'm a computer science student in Brussels. I turned a spare PC into an Ubuntu server and set up a local website over HTTPS. I'm using the same server to learn networking, Linux and application deployment.

## Lab architecture

```text
             FRITZ!Box
           Gateway / DHCP
                 |
              Home LAN
             /        \
      Windows PC     Ubuntu Server
       (client)      - UFW firewall
                     - SSH :22
                     - Nginx :80/:443
                         -> Static website
```

The Windows PC accesses the website and manages the server through SSH. This is the setup recorded in autumn 2026, not a fresh inspection.

## What I've tested

| Area | Result |
| --- | --- |
| [Networking](networking/README.md) | Reserved an IP address, checked routes and diagnosed a one-way ping problem |
| [Server](server/README.md) | Set up SSH, file permissions and a local HTTPS website |
| [Operations](operations/README.md) | Detected an HTTP failure with a Bash check; tested file backup and restore |

## Next step

Recheck the network and server, then host a small web application with a database. The application is still planned.

[Architecture and project plan](docs/architecture.md)

Some earlier exercises were guided. AI has assisted my learning and documentation; the reports distinguish my lab results from work I haven't verified.
