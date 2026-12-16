# Networking

This section documents how the lab's client, router and server communicate, and how network problems are investigated. It is the networking component of the application-hosting project.

## Existing work

The results below are from October 2026 and need revalidation. No new tests are claimed as completed.

| Topic | Documented result | Evidence |
| --- | --- | --- |
| DHCP | Router-side IPv4 reservation configured; lease renewal not tested | [Report](../docs/INFRASTRUCTURE.md#1-lan-addressing-and-dhcp-reservation) · [Screenshot](../docs/evidence/02-router-dhcp-reservation.png) |
| ICMP / firewall | One-way ping investigated; four replies after correcting Windows inbound rule scope | [Report](../docs/INFRASTRUCTURE.md#2-network-access-firewalls-and-ssh) · [Before](../docs/evidence/03-icmp-blocked.png) · [After](../docs/evidence/05-icmp-recovered.png) |
| TCP / firewall | HTTP access investigated; later client-specific SSH and web rules tested | [Report](../docs/Learning/Week2.md#what-i-changed) |
| Routing | Local versus gateway traffic examined with route and ARP tools | [Report](../docs/Learning/Week4.md) · [Screenshot](../docs/evidence/routing-redacted.png) |
| Name resolution | Windows hosts-file mapping used; not a dedicated DNS service | [Report](../docs/INFRASTRUCTURE.md#3-nginx-and-local-name-resolution) |
| HTTP / TLS | Redirect and HTTPS response tested with explicit certificate verification | [Report](../docs/INFRASTRUCTURE.md#5-verification-from-windows) |

## Current work

First, revalidate the topology, IP configuration and reachability of the existing services. Then observe packet traffic between Windows and Ubuntu and explain the findings. Use read-only checks initially.

Future work includes packet analysis, addressing, routing, DNS/DHCP, transport protocols and controlled connectivity failures. VLANs, dynamic routing and other enterprise exercises that do not fit the home network will be performed in an isolated simulator and labeled accordingly.

## How results are organized

Add a short report for each meaningful experiment or investigation, with its relevant configuration and sanitized evidence in the same folder when needed. Record the question, setup, observations, explanation and verification. Link to it from this page. Keep course notes and the learning roadmap outside the public portfolio.

[Main project](../README.md) · [Infrastructure details](../docs/INFRASTRUCTURE.md)
