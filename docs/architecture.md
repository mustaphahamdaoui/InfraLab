# Architecture and inventory

Last documented in October 2026; the running environment has not been inspected since the restart of this project.

![Physical server](Server.jpg)

```text
                     Internet
                        |
                     FRITZ!Box
                   DHCP / gateway
                        |
                  Home Ethernet LAN
                   /              \
             Windows client      Ubuntu Server
                                 enp5s0 / DHCPv4
                                 UFW
                                 TCP 22: SSH
                                 TCP 80: Nginx redirect
                                 TCP 443: Nginx TLS
                                 /var/www/infralab/index.html
```

| Component | Last documented configuration |
| --- | --- |
| Network | FRITZ!Box IPv4 DHCP reservation for Ubuntu; Windows and Ubuntu on the home LAN |
| Server | Physical Ubuntu machine, Ethernet interface enp5s0 |
| Client | Windows workstation, PowerShell and curl.exe |
| Access | SSH from Windows; later client-scoped IPv4 firewall rules |
| Web | Nginx named virtual host infra.test, static page, HTTP redirect to HTTPS |
| Name resolution | Windows hosts-file entry; not a dedicated DNS service |
| TLS | Self-signed certificate for infra.test, explicitly supplied to curl |
| Operations | Bash health-check prototype, scheduled checks reported in October; isolated backup restore |

The earlier infrastructure notes recorded broad SSH access; the subsequent October 15–19 log records narrower client-specific rules. Neither describes a freshly checked state. Blocked traffic from another client was not independently tested.

## Next inventory

Confirm interfaces, address/prefix, routes, DHCP reservation, listeners and service reachability using read-only checks. Update this document with observed values (redact identifiers) before modifying services. The repository name can change without altering server paths or certificate names.

## Planned application architecture

A backend behind Nginx with persistent data, logging, backups and repeatable deployment. The exact stack is undecided. No public exposure is planned for the initial deployment.

[Networking](../networking/README.md) · [Web configuration](../nginx/README.md) · [Operations](../operations/README.md)

[Original October records](https://github.com/mustaphahamdaoui/InfraLab/tree/b889ac77245c44082c7b38bc908bff183a96efac) (full history, including previous learning notes and screenshots).
