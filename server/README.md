# Server administration

October 2026 — previous lab exercises, pending revalidation.

## Administration

I used SSH from Windows to manage Ubuntu and inspected ssh.service and ssh.socket to understand socket activation.

I created a test user (labreader) and group (devs) for a root-owned directory at /srv/infralab-share. The directory mode was 750 and the test file mode was 640. I confirmed the test user could read it while my normal account could not. I did not repeat the final write-denial test.

I investigated a systemd 200/CHDIR error, restored a missing ExecStart and removed an incorrect WorkingDirectory override. I also inspected Nginx logs and journalctl, found a CPU-intensive test process with ps and top (it timed out before I stopped it), and removed a 1 GiB test file in /var/tmp. Disk usage returned to about 8 GiB used on the root filesystem.

## Troubleshooting: port conflict

A temporary service reported Address already in use on 127.0.0.1:18765. I used `ss`, `ps` and `systemctl status` with the PID to find the unit owning the listening python3 process.

I stopped the conflicting temporary unit, started the reporting service and verified the expected listener.

The fault was created by an AI-generated training script and I received help during parts of the diagnosis. I want to repeat this independently.

![Recovered listener](evidence/port-recovered.png)

[Linux evidence](evidence/)

## Hosted service

[Nginx configuration and HTTPS tests](nginx/README.md) — the original static website. A backend and database will be added when deployed.
