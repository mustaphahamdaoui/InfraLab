# Architecture and deployment plan

## Existing lab — last recorded in October 2026

![My physical server](server.jpg)

| Device | Role |
| --- | --- |
| FRITZ!Box | Router, default gateway and DHCP |
| Windows PC | Client and remote administration |
| Physical Ubuntu server | OpenSSH, UFW and Nginx |

Ubuntu used DHCP on Ethernet (enp5s0), with a reservation on the router. Windows and Ubuntu shared the home LAN. Local traffic between devices on the same subnet does not need to be routed through the default gateway.

| Service | Last recorded configuration |
| --- | --- |
| SSH | TCP 22, access from the Windows test client |
| HTTP | TCP 80, redirect to HTTPS |
| HTTPS | TCP 443, self-signed certificate for infra.test |
| Website | /var/www/infralab/index.html |
| Name resolution | Windows hosts file |
| Firewall | Client-specific IPv4 allow rules for SSH and web traffic after later October changes |

The earlier SSH rules were broader; I later restricted them and tested a new connection. I did not test denied access from a second client. The running setup has not been rechecked, and the saved Nginx files retain their original server paths.

## Next deployment — planned, not implemented

The aim is one small local application with persistent data, using the existing server. A simple internal device inventory or a project from my application-development degree is a possible choice. The application and stack are still undecided.

```mermaid
flowchart LR
    C["Windows browser"]
    subgraph HOST["Same Ubuntu server · proposed deployment"]
        N["Nginx reverse proxy"]
        A["Web application"]
        D["Database"]
        N -->|"Internal HTTP"| A
        A -->|"Local database access"| D
    end
    C -->|"HTTPS"| N
```

Initially the application stays on the home network. No Internet-facing service, extra server, virtual machines or containers are required for this first deployment.

| Deliverable | How I will check it |
| --- | --- |
| Network and server baseline | Confirm addresses, route selection and client access; explain observed packet traffic |
| Working application | Use the application from Windows, write data and verify it persists after restart |
| Service operations | Detect a controlled fault, inspect logs, restore a test backup and verify recovery |
| Repeatable deployment | Reproduce the setup from versioned instructions and configurations |

Add automation, containers or cloud only when they help operate this service. The detailed networking and Linux study plan stays outside this repository. Simulated networking exercises will be clearly separated from the physical network.

[Original October records](https://github.com/mustaphahamdaoui/InfraLab/tree/b889ac77245c44082c7b38bc908bff183a96efac) preserve the full earlier lab history and practice scripts.
