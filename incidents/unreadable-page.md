# Unreadable web page

October 2026 · injected training fault, not solved independently

The exercise changed the lab index file permissions to mode 000. Nginx could remain active and listening while its worker could not read the file.

I spent about 40 minutes checking DNS, ports, TLS, Nginx state and network configuration without locating the permissions cause. An IP-only request selected the wrong virtual host, and HTTPS by IP caused a certificate-name mismatch.

[Service active during investigation](evidence/18-service-active-during-investigation.png)

The cause was later explained to me. The available evidence does not establish independent diagnosis or manual recovery. A better approach is to reproduce the actual URL and response, inspect logs and verify file access. This case is retained as a lesson in failed hypotheses, not a solved incident.
