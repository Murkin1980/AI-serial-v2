# AI Serial Studio

Protected read-only production dashboard for AI Serial in the existing private repository. The owner-only **Доступ** section manages the dedicated Cloudflare KV email allowlist after Google sign-in. GitHub remains the source of canon.

## Current state

The dashboard indexes 14 character profiles, including 12 approved visual masters displayed as local protected assets, plus three documented episodes and pinned GitHub source links. It separates confirmed production states from missing artifacts and does not invent readiness percentages.

`studio/index.html` is a static snapshot. `studio/worker.js` gates every request and provides the owner-only allowlist API. See [DEPLOYMENT.md](DEPLOYMENT.md) for required Google IdP configuration before deployment.

Do not serve `studio/` through an unprotected static host: the HTML and image files are private project material.
