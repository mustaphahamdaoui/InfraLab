# InfraLab

I'm a computer science student in Brussels. I turned a spare PC into an Ubuntu server and set up a local website over HTTPS. I'm using the same server to learn networking, Linux and application deployment.

## Current build · Order 58

A warehouse scanner retries a stock movement. The service can return HTTP 200 while the balance is wrong. The first exercise is to trace a failed connection, then check the number behind the response.

Run this from the repository root with Python 3 on Ubuntu. The exercise only listens on the local machine and uses fictional data.

```bash
python3 lab
```

[Start the lab](lab/README.md) · [Sample scans](lab/scans.csv) · [Stock calculation](lab/stock.py)

The starter code has deliberate faults. The checks are practice targets. A persistent database and deployment behind Nginx are still planned.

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

## Earlier lab results

| Area | Result |
| --- | --- |
| [Networking](networking/README.md) | Reserved an IP address, checked routes and diagnosed a one-way ping problem |
| [Server](server/README.md) | Set up SSH, file permissions and a local HTTPS website |
| [Operations](operations/README.md) | Detected an HTTP failure with a Bash check; tested file backup and restore |

## Next step

Recheck the Ubuntu network path, fix the scanner checks and repeat the same order after a clean restart.

[Architecture and project plan](docs/architecture.md)

Some earlier exercises were guided. The new practice harness and documentation were prepared with AI assistance. The earlier reports describe experiments on my own equipment.
