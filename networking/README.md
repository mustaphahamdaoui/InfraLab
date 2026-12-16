# Networking

These are my earlier lab results from October 2026. I am starting by checking the actual network again.

## IP addressing and routing

Ubuntu receives its address through DHCP. I used `ip -br addr`, `networkctl status enp5s0` and Windows `ipconfig` to identify the interfaces. I set a reservation on the FRITZ!Box to keep the server address consistent. I confirmed the router saved the setting, but did not test a lease renewal.

I also used `arp -a`, `tracert -d`, `ip -4 route` and `ip route get` to distinguish local traffic from traffic using the gateway.

![Route selection showing the Ethernet interface](../docs/images/network-route.png)

*The output shows the interface selected by Linux for a destination. Addresses are redacted. I also practised /25 and /26 subnetting.*

## Firewall configuration

The Nginx page worked locally but not from Windows. UFW was blocking inbound TCP 80. I added a rule for the Windows test computer and later restricted TCP 443 the same way.

I also removed broad IPv4 and IPv6 SSH allow rules, leaving IPv4 rules for my Windows client on ports 22, 80 and 443. A fresh SSH connection and HTTPS request worked from Windows.

![UFW rules for HTTP, HTTPS and SSH](../docs/images/network-firewall.png)

*The three allow rules are visible, with source addresses hidden. I did not test denied access from a second client.*

## Troubleshooting: ping worked in only one direction

Windows could ping Ubuntu, but Ubuntu could not ping Windows. The Windows inbound ICMPv4 Echo Request rule had the wrong address scope. I corrected the rule to use Ubuntu as the remote/source address.

![Four successful ping replies](../docs/images/network-ping-recovery.png)

*Result: 4 packets sent, 4 received, 0% packet loss. This confirmed ICMP connectivity, not access to every service.*

## Current task

Recheck addresses, routes and connectivity. Then capture traffic between Windows and Ubuntu and explain how a packet reaches the server. Exercises requiring VLANs or extra routers will use a separate simulator.
