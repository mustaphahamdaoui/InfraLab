# LAN addressing and routing

October 2026 · historical configuration and observations

The Ubuntu server used DHCPv4 on Ethernet. I identified its interface with `ip -br addr` and `networkctl status enp5s0`, then identified the Windows LAN interface with `ipconfig`. A reservation for the server was enabled on the FRITZ!Box so its address would remain consistent for client-specific firewall rules.

This is a router-side DHCP reservation, not a manually configured static IP. I confirmed the setting remained selected; lease renewal or reboot was not tested.

[Ubuntu interface](evidence/01-ubuntu-dhcp-networkctl.png) · [Router reservation](evidence/02-router-dhcp-reservation.png)

Later routing exercises used `arp -a`, `tracert -d`, `ip -4 route` and `ip route get` to distinguish local traffic from default-gateway traffic. I also practised /25 and /26 subnetting.

![Routing observation](evidence/routing-redacted.png)

**Next:** verify the current address, prefix, gateway and route selection. No enterprise routing protocol or VLAN configuration is claimed here.
