# Lab setup

Last documented in October 2026. Current state still needs checking.

```text
             Internet
                |
             FRITZ!Box
          Gateway / DHCP
                |
          Home Ethernet LAN
            /         \
       Windows       Ubuntu
       client        server
                     SSH / Nginx / UFW
```

| Component | Last documented setup |
| --- | --- |
| Router | FRITZ!Box; DHCP reservation for Ubuntu |
| Server | Physical Ubuntu server, Ethernet |
| Client | Windows workstation |
| Test services | SSH; Nginx HTTP and HTTPS |
| Name resolution | Windows hosts-file entry for infra.test |
| Firewall | UFW; web rules scoped to the Windows test client |

The [Nginx files](nginx/) are retained from the earlier setup. They are not a verified copy of today's running configuration.

Before making changes, confirm the interfaces, addresses, gateway, DHCP reservation and service availability. Update this page with what is actually observed.

[Original infrastructure documentation](https://github.com/mustaphahamdaoui/InfraLab/blob/b889ac77245c44082c7b38bc908bff183a96efac/docs/INFRASTRUCTURE.md)
