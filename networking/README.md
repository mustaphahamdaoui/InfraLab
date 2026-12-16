# Networking experiments

Current learning priority. The first experiment is planned; no new tests are claimed as completed.

## First experiment: follow a packet

Goal: explain how the Windows client communicates with the Ubuntu server.

1. Identify both endpoints, their network prefixes and default gateways.
2. Predict which devices handle local traffic and traffic to a remote destination.
3. Observe local traffic using Wireshark on Windows or tcpdump on Ubuntu, if available.
4. Identify Ethernet, IP and ICMP fields. Note whether an ARP exchange is visible.
5. Explain the observations in your own words and compare them with your prediction.

Use the existing network without modifying router or firewall settings. If an observation cannot be reproduced safely, document the limitation.

## Recording results

Create an individual Markdown file only when an experiment is worth keeping. Include the question, setup, prediction, commands or capture filters used, observations, explanation and limitations. Add sanitized evidence if it helps explain the result.

Later exercises involving VLANs, multiple routers, routing protocols or deliberate network faults should use isolated simulations rather than disrupt the home LAN.
