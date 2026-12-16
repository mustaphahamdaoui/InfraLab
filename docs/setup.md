# Lab setup

October 2026 — last recorded configuration.

![My server](server.jpg)

| Device | Role |
| --- | --- |
| FRITZ!Box | Router, gateway and DHCP |
| Windows PC | Client and remote administration |
| Physical Ubuntu server | SSH, UFW and Nginx |

Ubuntu used DHCP on Ethernet (enp5s0), with a reservation on the router. Windows and Ubuntu shared the home LAN.

| Service | Configuration |
| --- | --- |
| SSH | TCP 22, access from the Windows test client |
| HTTP | TCP 80, redirect to HTTPS |
| HTTPS | TCP 443, self-signed certificate for infra.test |
| Website | /var/www/infralab/index.html |
| Name resolution | Windows hosts file |
| Firewall | Client-specific IPv4 allow rules for SSH and web traffic after the later October changes |

The earlier SSH rules were broader; I later restricted them and tested a new connection. I did not test denied access from a second client.

The setup still needs rechecking. The existing Nginx files retain their original server paths. No backend, database or public-facing deployment yet.

[Project plan](project-plan.md) · [Original October records](https://github.com/mustaphahamdaoui/InfraLab/tree/b889ac77245c44082c7b38bc908bff183a96efac)
