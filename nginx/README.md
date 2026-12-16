# Nginx web service

October 2026 · local static website, pending revalidation

The saved [configuration](infralab.conf) serves [index.html](index.html) under `infra.test`. The installed paths were `/etc/nginx/sites-available/infralab` and `/var/www/infralab`; these names are retained to avoid breaking the existing setup.

- TCP 80 redirects to HTTPS; TCP 443 serves the static page.
- A Windows hosts-file entry maps infra.test to the server. An IP-only HTTP request could select the Nginx default site.
- The self-signed certificate includes DNS:infra.test in its SAN. Its recorded validity was 13 October 2026 to 13 October 2027. The private key remains on the server.
- The public certificate was transferred to Windows using SCP and supplied explicitly to curl. Windows did not trust it system-wide.

## Verification

| Test | Recorded result |
| --- | --- |
| ss -lntp | Nginx listening on TCP 80 and 443 |
| curl.exe -I http://infra.test | HTTP 301 redirect |
| curl.exe https://infra.test | Untrusted-root error |
| curl.exe --cacert ... https://infra.test | Expected HTML with certificate verification |
| curl.exe -L --cacert ... http://infra.test | Redirect followed; webpage returned |

[Virtual host](evidence/08-nginx-virtual-host-header.png) · [Certificate](evidence/10-tls-certificate-san.png) · [TLS verification](evidence/15-https-validation-and-trust.png) · [Redirect test](evidence/17-verified-redirect-end-to-end.png)

An earlier exercise recovered from an incorrect Windows hosts entry. The redirect-loop exercise is documented [here](../incidents/redirect-loop.md).

This is not yet a reverse proxy for an application or a production TLS setup. HSTS is not configured. Recheck the live configuration and certificate before extending it.
