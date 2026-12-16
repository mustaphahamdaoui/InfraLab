# IP addressing and routing

October 2026

I checked the interfaces on Ubuntu with `ip -br addr` and `networkctl status enp5s0`, and on Windows with `ipconfig`. Ubuntu received its IPv4 address through DHCP.

I enabled an IPv4 reservation on the FRITZ!Box to keep the server address consistent for firewall rules. This is not a static address configured on Ubuntu. I checked that the router saved the setting, but did not test a lease renewal.

[Interface output](evidence/ubuntu-interface.png) · [DHCP reservation](evidence/dhcp-reservation.png)

Later I used `arp -a`, `tracert -d`, `ip -4 route` and `ip route get` to look at local traffic versus traffic using the gateway. I practised /25 and /26 subnetting.

![Route selection](evidence/route-selection.png)

I need to check the current addresses, prefixes and routes before updating this report.
