# Lab setup

Based on the October 2026 [infrastructure record](../archive/previous/docs/INFRASTRUCTURE.md). This is the last documented setup, not a fresh inspection of the running server.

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

| Component | Last documented configuration |
| --- | --- |
| Router | FRITZ!Box, IPv4 DHCP reservation for Ubuntu |
| Server | Physical Ubuntu server, Ethernet interface enp5s0 |
| Client | Windows workstation |
| Remote access | SSH |
| Web service | Nginx, TCP 80 redirecting to 443, self-signed TLS |
| Name resolution | Windows hosts-file entry for infra.test, not a dedicated DNS service |
| Firewall | UFW, web access restricted to the test client |

The [saved Nginx configuration](../nginx/infralab.conf) is unchanged. The current server configuration may differ.

## First check: inventory

- Confirm network interfaces, IP addresses, subnet prefixes and gateway on both computers.
- Check whether the documented DHCP reservation still exists.
- Identify listening ports and verify whether SSH and Nginx respond.
- Record discrepancies before changing anything.

Use read-only checks initially. Keep actual public IPs, credentials, private keys, MAC addresses and sensitive output out of the public repository. Update this document with observed results only.
