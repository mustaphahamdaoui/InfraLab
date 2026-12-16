# Project plan

The objective is to operate a useful application on my own infrastructure, not to collect unrelated tools or publish course notes.

The existing physical server and local network remain the foundation. The exact application and technology stack will be selected after networking and Linux fundamentals are consolidated. A small project from my application-development degree is one option.

## 1. Network and service baseline — current

Revisit the existing Ubuntu server, Windows client and router using read-only checks first. Apply networking concepts to the actual lab: addressing, routing, DHCP, name resolution, TCP connections, HTTP/TLS and firewall behavior.

**Acceptance:** the topology and service access are documented from fresh observations; local connectivity and web requests can be explained and diagnosed independently. Enterprise networking exercises that do not fit the physical network are done in an isolated simulator.

## 2. Host a real application

Select a small application with a backend and persistent data. Deploy it on the existing server, initially on the local network. Configure the service, database access and reverse proxy as needed. Keep secrets outside Git.

**Acceptance:** the application is reachable from the client, can perform a meaningful operation using persistent data, and can be restarted and diagnosed independently. Document the deployment and its dependencies.

## 3. Operate and improve the service

Build on Linux administration skills: service lifecycle, permissions, logs, resource usage, access control, backups and restoration. Revalidate the existing health-check prototype before extending it. Test controlled failures in a safe environment.

**Acceptance:** a documented backup can be restored; service failures can be detected, investigated and verified after recovery. Record actual test results and limitations.

## 4. Make deployment repeatable

Introduce scripting, configuration management, automated checks, containers or CI/CD when they solve a demonstrated problem. Add cloud or hybrid infrastructure only after the local deployment works and the costs and security implications are understood.

**Acceptance:** a documented deployment or recovery can be reproduced without relying on unexplained generated code. Any new technology has a practical justification and verified results.

## Learning and publication

Networking is the current study focus; Linux administration follows. The detailed curriculum is kept outside this project. A lab exercise becomes portfolio content only if it answers a technical question, supports the hosted service, or demonstrates a useful configuration or diagnosis. Keep earlier records for reference, distinguish historical and simulated results from current observations, and do not claim planned capabilities as implemented.
