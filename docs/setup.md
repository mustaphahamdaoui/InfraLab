# Lab setup

Last documented: October 2026. I still need to check the running configuration again.

| Device | Role |
| --- | --- |
| FRITZ!Box | Router, gateway and DHCP |
| Windows PC | Client and remote administration |
| Physical Ubuntu server | SSH, UFW and Nginx |

![My server](server.jpg)

The Ubuntu server used DHCP on Ethernet (enp5s0). I set a reservation on the router. Windows and Ubuntu shared the home LAN.

| Service | Last recorded configuration |
| --- | --- |
| SSH | TCP 22, access from the Windows client |
| HTTP | TCP 80, redirect to HTTPS |
| HTTPS | TCP 443, local self-signed certificate for infra.test |
| Website | /var/www/infralab/index.html |
| Name resolution | Windows hosts file |
| Firewall | Client-specific IPv4 allow rules for SSH and web traffic after the later October changes |

The website is a static test page, not an application backend. No database or public-facing deployment yet. The [saved Nginx files](../services/nginx/) still use the original server paths.

The earlier SSH rules were broader; I later restricted them and tested a new connection. I did not test denied access from a second client.

[Network details](../networking/README.md) · [Web service](../services/nginx/README.md)

[Original October records](https://github.com/mustaphahamdaoui/InfraLab/tree/b889ac77245c44082c7b38bc908bff183a96efac) remain available in Git history, including the earlier learning notes, full screenshots and practice scripts.
