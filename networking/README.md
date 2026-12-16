# Networking

Network configuration and diagnostics for the physical application-hosting environment. This is the current study and implementation area.

## Documented work

| Area | Report |
| --- | --- |
| Address assignment and routing | [LAN addressing and routing](addressing-and-routing.md) |
| Host reachability and firewall policies | [Network access and firewall rules](connectivity.md) |
| One-way ICMP traffic | [ICMP firewall investigation](../incidents/icmp-firewall.md) |
| Name resolution, HTTP and TLS | [Web service configuration](../nginx/README.md) |

## Next experiment: network baseline

Identify the Windows and Ubuntu interfaces, IP prefixes and gateways. Predict the path of a local packet and one destined outside the subnet. Observe Ethernet/IP/ICMP and any ARP exchange with a suitable packet capture. Compare the prediction against observed traffic and record a new dated report.

Use read-only checks first. Additional switching, VLAN and dynamic-routing exercises should use isolated simulations rather than disturb the home router. Publish only actual results, with the configuration and relevant redacted evidence beside the report.

October 2026 results below are historical and need revalidation; no new tests are claimed.
