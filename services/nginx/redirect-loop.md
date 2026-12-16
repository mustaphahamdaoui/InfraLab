# HTTP and HTTPS redirect loop

October 2026 · lab exercise

The test website did not load correctly. I found two competing redirects in the Nginx configuration:

```nginx
# HTTP
return 301 https://$host$request_uri;
# HTTPS (injected error)
return 302 http://$host$request_uri;
```

I removed the second redirect from the HTTPS server block.

[Before](evidence/redirect-loop.png) · [Edited configuration](evidence/redirect-fix.png)

I reported that the site worked again, but I did not save a final end-to-end curl test. The fault was introduced using an AI-generated practice script. Next time I want to inspect the response headers and redirect chain earlier.

In a separate permissions exercise I spent about 40 minutes checking DNS, ports and certificates without finding the cause. The file permissions problem was later explained to me; I did not solve it independently. The [original learning notes](https://github.com/mustaphahamdaoui/InfraLab/tree/b889ac77245c44082c7b38bc908bff183a96efac/docs/Learning) contain that exercise.
