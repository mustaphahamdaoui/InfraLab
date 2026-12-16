# Nginx

October 2026 — local static website, not yet retested.

I configured a named virtual host for infra.test. The Windows hosts file mapped the name to the server's LAN address; this was not a dedicated DNS service.

The saved configuration redirects HTTP on port 80 to HTTPS on port 443 and serves a static page. The self-signed certificate has DNS:infra.test in its SAN. The private key stayed on the server.

[Configuration](infralab.conf) · [Static page](index.html)

## Tests from Windows

| Test | Result |
| --- | --- |
| curl.exe -I http://infra.test | HTTP 301 |
| curl.exe https://infra.test | Certificate not trusted by default |
| curl.exe --cacert ... https://infra.test | Expected HTML |
| curl.exe -L --cacert ... http://infra.test | Redirect followed and page returned |

I copied only the public certificate to Windows with SCP. Supplying it to curl did not install it as trusted system-wide. I also corrected a deliberately incorrect hosts entry during an exercise.

## Troubleshooting: redirect loop

The site did not load correctly. HTTP redirected to HTTPS, and the HTTPS server block redirected back to HTTP. I removed the second redirect. I reported recovery but did not save a final end-to-end curl test. The fault was introduced with an AI-generated practice script.

In a separate permissions exercise I spent about 40 minutes checking DNS, ports and certificates without finding the cause. The file permissions problem was later explained to me; I did not solve it independently.

![HTTPS verification from the original setup](evidence/https-verification.png)

[Nginx evidence](evidence/)

Next I need to check the live configuration and certificate. This is not yet a reverse proxy for an application.
