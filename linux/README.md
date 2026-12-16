# Linux

October 2026

I used SSH from Windows to manage the Ubuntu server. I looked at ssh.service and ssh.socket to understand why a service can start on demand.

[SSH socket output](evidence/ssh-socket.png)

## Permissions

I created a test user (labreader) and group (devs) for a root-owned directory at /srv/infralab-share. The directory mode was 750 and the test file mode was 640. I confirmed the test user could read the file and my normal account could not. I did not repeat the final write-denial test.

[Group access test](evidence/group-access.png)

## Services, logs and resources

- Investigated a systemd 200/CHDIR error in a test service. Restored a missing ExecStart and removed the incorrect WorkingDirectory override.
- Used Nginx access/error logs and journalctl to inspect service behavior.
- Used ps and top to identify a CPU-intensive test process; it timed out before I stopped it.
- Found and removed a 1 GiB test file in /var/tmp. Disk usage returned to about 8 GiB used on the root filesystem.

[Port conflict investigation](port-conflict.md)

These are earlier learning exercises, not a fresh audit of the server. I will revisit them during Linux administration.
