# TCP port conflict

October 2026 · injected training fault, partly guided investigation

**Symptom:** A temporary service reported Address already in use on 127.0.0.1:18765.

**Investigation:** Used ss to find the listening python3 process, ps to inspect its PID, and systemctl status with that PID to identify the owning temporary systemd unit.

**Change and verification:** Stopped the conflicting temporary unit, started the reporting service, and verified the expected listener.

[Initial conflict](evidence/week02-incident-port-conflict.png) · [Recovered listener](evidence/week02-incident-recovered-listener.png)

The fault was created by an AI-generated script; parts of the diagnosis were guided. Repeat independently in an isolated environment before claiming mastery.
