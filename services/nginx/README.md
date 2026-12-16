# Nginx

October 2026

I configured a named virtual host for infra.test on Ubuntu. The Windows hosts file mapped that name to the server's LAN address. This was not a dedicated DNS service.

The [saved configuration](infralab.conf) redirects HTTP on port 80 to HTTPS on port 443 and serves a [static page](index.html). I used a self-signed certificate with DNS:infra.test in its SAN. The private key was kept on the server.

## Tests from Windows

| Test | Result |
| --- | --- |
| curl.exe -I http://infra.test | HTTP 301 |
| curl.exe https://infra.test | Certificate not trusted by default |
| curl.exe --cacert ... https://infra.test | Expected HTML |
| curl.exe -L --cacert ... http://infra.test | Redirect followed and page returned |

[Virtual host](evidence/virtual-host.png) · [Certificate](evidence/certificate.png) · [HTTPS verification](evidence/https-verification.png) · [Redirect test](evidence/redirect-test.png)

I copied only the public certificate to Windows with SCP. Supplying it to curl did not install it as trusted system-wide. I also corrected a deliberately incorrect hosts entry during an exercise.

[Redirect loop investigation](redirect-loop.md)

This is still a static test site, not a reverse proxy to a working backend. The live configuration and certificate need checking again.
