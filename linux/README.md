# Linux administration

October 2026 · historical lab work, pending revalidation

| Area | Work performed |
| --- | --- |
| Remote access | SSH from Windows; inspected ssh.service and ssh.socket |
| Permissions | Created labreader and devs group; root-owned share with directory mode 750 and test file 640 |
| Services | Investigated a simulated systemd 200/CHDIR error and recovered a temporary service after removing a bad WorkingDirectory drop-in |
| Logs | Examined Nginx access/error logs and journal entries; a 404 did not necessarily appear in error.log |
| Processes | Used ps and top to identify a CPU-intensive test process; it timed out before I stopped it |
| Storage | Found and removed a controlled 1 GiB test file in /var/tmp; root filesystem usage returned to approximately 8 GiB used |

[SSH socket evidence](evidence/06-ssh-socket-active.png) · [Group access test](evidence/week02-group-access-check.png)

The access test confirmed labreader could read the file and my normal account could not. The final write denial was not retested. The systemd exercise included an accidental ExecStart removal, which was restored before recovering the unit.

A related [port-conflict investigation](../incidents/port-conflict.md) shows how a listener was traced back to its owning service. The diagnosis was partly guided.

The next Linux milestone will revalidate the actual server and prepare it to host an application.
