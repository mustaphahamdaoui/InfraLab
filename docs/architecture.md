# Architecture

## Existing setup

![The physical Ubuntu server and home router](images/server.jpg)

I reused an old PC as a physical Ubuntu server. My Windows PC is the client and the FRITZ!Box supplies DHCP and the default gateway. Both computers are on the home LAN.

| Component | Last recorded configuration |
| --- | --- |
| Ubuntu network | Ethernet (enp5s0), IPv4 via DHCP reservation |
| Firewall | UFW, client-specific IPv4 rules for SSH and web traffic |
| SSH | TCP 22 |
| Nginx | TCP 80 redirects to HTTPS on TCP 443 |
| Local website | infra.test, static HTML in /var/www/infralab |
| Name resolution | Windows hosts file |
| TLS | Self-signed certificate, explicitly supplied to curl |

The last records are from October–early November 2026. I still need to confirm the current configuration. The server is a local lab, not a production or public-facing deployment.

## Next deployment

I want to host a small application with persistent data on the same server. The application and technology stack have not been selected yet.

```text
Windows browser
       | HTTPS
       v
+------- Ubuntu Server -------+
| Nginx reverse proxy          |
|          | local HTTP       |
|          v                  |
| Web application (planned)   |
|          | data access      |
|          v                  |
| Database (planned)          |
+-----------------------------+
```

The reverse-proxy configuration is also planned; the existing Nginx site serves static HTML.

| Step | Result I want to demonstrate |
| --- | --- |
| Network | Explain packet paths and verify client-to-server access |
| Linux | Manage the services, logs, permissions and storage |
| Application | Use it from Windows and verify data persists after restart |
| Operations | Detect a failure and restore a test backup |
| Deployment | Reproduce the setup using documented commands or automation |

I'll add containers or cloud only when they help run this application. The detailed study plan is separate from GitHub.

[Original lab records](https://github.com/mustaphahamdaoui/InfraLab/tree/b889ac77245c44082c7b38bc908bff183a96efac) preserve the full earlier work, including guided exercises and additional screenshots.
