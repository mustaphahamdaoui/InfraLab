# Network access and firewall rules

October 2026 · historical lab configuration

Initially Windows could ping Ubuntu but not the reverse. Correcting the source scope of the Windows ICMPv4 inbound rule restored four of four replies. [Investigation](../incidents/icmp-firewall.md).

Nginx initially responded locally but not from Windows. UFW was denying inbound TCP 80. I added a web rule restricted to the Windows test computer and later applied the approach to TCP 443. [HTTP firewall evidence](evidence/07-ufw-http-client-only.png).

During the next lab session I removed the broad IPv4/IPv6 SSH allow rules, leaving client-specific IPv4 allow rules for SSH, HTTP and HTTPS. A fresh IPv4 SSH connection and HTTPS request from Windows succeeded.

![Recorded UFW rules](evidence/week02-ssh-ufw-restricted.png)

The negative test from a second client was not performed. The current policy and IPv6 behavior need rechecking.

For later diagnosis I used `Test-NetConnection` on TCP 443 and distinguished hosts-file resolution from DNS. See the [web service report](../nginx/README.md) for certificate and hostname tests.
