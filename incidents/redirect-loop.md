# HTTP/HTTPS redirect loop

October 2026 · injected training fault

**Symptom:** The internal website did not load correctly.

**Finding:** HTTP redirected to HTTPS, while the HTTPS virtual host redirected back to HTTP. Both directives were syntactically valid.

```nginx
# HTTP
return 301 https://$host$request_uri;
# Injected HTTPS mistake
return 302 http://$host$request_uri;
```

**Change:** Removed the second redirect from the HTTPS server block.

[Opposing redirects](evidence/19-original-opposing-redirects.png) · [Edited configuration](evidence/20-original-https-config-after-edit.png)

**Verification limit:** Recovery was reported after the edit, but no fresh end-to-end curl capture was saved for this exercise. The fault script was AI-generated. A syntax check alone cannot establish that the redirect chain behaves correctly.
