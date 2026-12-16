# One-way ICMP connectivity

October 2026 · actual lab configuration issue, pending revalidation

**Symptom:** Windows could ping Ubuntu, but Ubuntu could not ping Windows.

**Finding:** The Windows inbound ICMPv4 Echo Request rule had the wrong address scope. The Ubuntu IP needed to be treated as the remote/source address, not the Windows local address.

**Change and result:** Corrected the scope. Ubuntu then received four of four ping replies. This demonstrated ICMP connectivity, not access to every service.

[Failed ping](evidence/03-icmp-blocked.png) · [Rule scope](evidence/04-windows-firewall-icmp-scope.png) · [Recovered ping](evidence/05-icmp-recovered.png)

The current configuration has not been retested. Repeat safe connectivity checks before making any firewall changes.
