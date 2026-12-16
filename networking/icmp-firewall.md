# Ping worked in only one direction

October 2026 · lab configuration problem

Windows could ping Ubuntu, but Ubuntu could not ping Windows. The issue was the address scope of the Windows inbound ICMPv4 Echo Request rule. I had to use the Ubuntu IP as the remote/source address, not the Windows local address.

After correcting the rule, Ubuntu received all four ping replies.

[Before](evidence/icmp-before.png) · [Rule scope](evidence/icmp-rule.png) · [After](evidence/icmp-after.png)

This only confirmed ICMP connectivity. It did not prove that SSH or HTTPS was reachable. I haven't repeated the test since returning to the project.
