# Networking

October 2026 — previous lab results; current setup still needs checking.

## Addressing and routing

I checked the interfaces using `ip -br addr`, `networkctl status enp5s0` and Windows `ipconfig`. Ubuntu received its IPv4 address through DHCP. I enabled a reservation on the FRITZ!Box to keep the address consistent for firewall rules. I confirmed the setting was saved, but did not test lease renewal.

I used `arp -a`, `tracert -d`, `ip -4 route` and `ip route get` to distinguish local traffic from traffic using the gateway. I also practised /25 and /26 subnetting.

## Connectivity and firewall

Nginx worked locally but not from Windows. UFW blocked TCP 80. I added a rule for the Windows test computer and later restricted TCP 443 the same way.

I removed broad IPv4 and IPv6 SSH allow rules, leaving client-specific IPv4 rules for SSH, HTTP and HTTPS. A new IPv4 SSH connection worked and the HTTPS site remained reachable. I did not test denied access from another client or recheck IPv6.

## Troubleshooting: one-way ping

Windows could ping Ubuntu, but Ubuntu could not ping Windows. The Windows inbound ICMPv4 Echo Request rule had the wrong address scope. I corrected it to use Ubuntu as the remote/source address. Ubuntu then received four of four replies.

This confirmed ICMP reachability, not SSH or HTTPS access.

![Ping after correcting the firewall rule](evidence/icmp-after.png)

[Network evidence](evidence/)

## Next

Check the interfaces, addresses, routes and service access again. Capture traffic between Windows and Ubuntu and explain the packet path. Practise VLANs and routing protocols in a separate simulation where extra equipment is needed.
