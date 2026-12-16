# Firewall and connectivity

October 2026

Nginx worked on Ubuntu but was not reachable from Windows. UFW was blocking inbound TCP 80. I added a rule for the Windows test computer and later restricted TCP 443 in the same way.

[HTTP firewall rule](evidence/http-firewall.png)

I later removed the general IPv4 and IPv6 SSH allow rules, leaving IPv4 rules for my Windows client on SSH, HTTP and HTTPS. A new IPv4 SSH connection worked, and I could still reach the HTTPS site.

![Client-specific UFW rules](evidence/ufw-rules.png)

I did not test a connection from another client to prove it was blocked. I also need to recheck the current rules and IPv6 access.

[One-way ping investigation](icmp-firewall.md) · [Nginx HTTPS tests](../services/nginx/README.md)
