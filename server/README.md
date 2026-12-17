# Server

Previous lab work, October 2026. The live server still needs rechecking.

## Linux administration

I used SSH from Windows to manage Ubuntu and examined ssh.service and ssh.socket to understand socket activation.

I created a test user (labreader) and group (devs) for a root-owned directory at /srv/infralab-share. The directory mode was 750 and the test file mode was 640.

![Read access for the test user and denied access for the normal account](../docs/images/server-permissions.png)

*The test user could read the file; my normal account received Permission denied. I did not repeat the final write-denial test.*

I also investigated a systemd 200/CHDIR error, restored a missing ExecStart and removed the incorrect WorkingDirectory override. I practised inspecting logs, CPU usage and disk space, including removing a 1 GiB test file in /var/tmp.

## Web service

I configured Nginx to serve a static website at infra.test. The name was mapped to the server's address in the Windows hosts file. Port 80 redirects to HTTPS on port 443.

The self-signed certificate includes DNS:infra.test in its SAN. I copied the public certificate to Windows with SCP; the private key remained on Ubuntu.

| Test from Windows | Result |
| --- | --- |
| HTTP request | 301 redirect to HTTPS |
| HTTPS with default trust | Untrusted-root error |
| HTTPS with the public certificate supplied to curl | Expected HTML returned |
| HTTP with redirect following and certificate verification | Website returned |

![HTTPS response with certificate verification and the default-trust error](../docs/images/server-https.png)

*The certificate worked when supplied explicitly to curl. Windows did not trust it system-wide.*

[Saved Nginx configuration](nginx/infralab.conf) · [Test page](nginx/index.html)

## Troubleshooting

In a guided exercise, a temporary service failed with Address already in use on 127.0.0.1:18765. I used ss, ps and systemctl status to trace the listener to its systemd unit. I stopped the conflicting temporary unit, started the reporting service and checked the port.

![Expected loopback listener after recovery](../docs/images/server-port-recovery.png)

*The screenshot shows python3 listening on 127.0.0.1:18765. The fault was introduced by an AI-generated exercise and I received help during the investigation.*

I also removed a competing HTTP/HTTPS redirect in an injected Nginx exercise, but did not save a final end-to-end verification. In a separate permissions exercise I did not independently find the cause. I need to repeat these exercises without assistance before claiming independent diagnosis.

The current site is static. My next deployment will add an application backend behind Nginx and persistent data.
