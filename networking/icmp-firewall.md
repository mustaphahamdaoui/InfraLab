# Ping works in only one direction

October 2026 — historical lab investigation, not yet revalidated.

## Problem

The Windows computer could ping Ubuntu, but Ubuntu could not ping Windows.

## Finding and change

The original lab record identifies the Windows inbound ICMPv4 Echo Request firewall rule as the cause. The scope was corrected so the Ubuntu address was treated as the remote/source address, not the Windows local address.

## Result

The recorded test after the change received 4 of 4 ping replies from Windows. This established ICMP reachability at the time, not that every TCP or UDP service was accessible.

## Evidence

- [Original report](https://github.com/mustaphahamdaoui/InfraLab/blob/b889ac77245c44082c7b38bc908bff183a96efac/docs/INFRASTRUCTURE.md#2-network-access-firewalls-and-ssh)
- [Failed ping](https://github.com/mustaphahamdaoui/InfraLab/blob/b889ac77245c44082c7b38bc908bff183a96efac/docs/evidence/03-icmp-blocked.png)
- [Successful ping](https://github.com/mustaphahamdaoui/InfraLab/blob/b889ac77245c44082c7b38bc908bff183a96efac/docs/evidence/05-icmp-recovered.png)

This summary was reorganized from earlier lab documentation with AI assistance. Repeat safe connectivity checks and explain the firewall behavior independently before treating the case as revalidated. Do not disable the firewall to test it.
