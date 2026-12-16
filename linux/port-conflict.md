# A service could not bind to its port

October 2026 · guided lab exercise

A temporary service reported Address already in use on 127.0.0.1:18765.

I used `ss` to find the listening python3 process, `ps` to inspect its PID and `systemctl status` with that PID to find the owning unit.

I stopped the conflicting temporary unit, started the reporting service and checked that it was listening on the expected port.

[Port conflict](evidence/port-conflict.png) · [Recovered listener](evidence/port-recovered.png)

The fault was created by an AI-generated training script and I received help during parts of the diagnosis. I want to repeat this exercise independently.
