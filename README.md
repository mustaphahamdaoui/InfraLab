# Homelab

I'm a computer science student in Brussels. I use a spare PC running Ubuntu Server to host services and learn networking, Linux and troubleshooting.

## Architecture

```text
             FRITZ!Box
          Gateway / DHCP
                 |
             Home LAN
             /      \
     Windows PC    Ubuntu Server
       Client      ├─ UFW firewall
                   ├─ SSH (22)
                   └─ Nginx (80/443)
                        └─ Test website
```

[Server photo and setup](docs/setup.md)

## Project

| Area | Work |
| --- | --- |
| [Networking](networking/README.md) | IP addressing, routing, firewall and connectivity |
| [Linux](linux/README.md) | SSH, permissions, services and logs |
| [Web hosting](services/nginx/README.md) | Nginx, HTTPS and redirects |
| [Operations](operations/README.md) | Health checks, scheduled tasks and backup |

**Next:** check the existing network and server, then host a web application with a database on the same machine.

The diagram and reports describe the October 2026 lab setup; I have not retested it yet. The application and database are planned. Some exercises were guided; I use AI for learning and documentation support.
