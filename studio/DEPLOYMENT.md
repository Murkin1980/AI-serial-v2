# AI Serial Studio deployment

Decision: EXTEND_EXISTING. Target `studio.salamat-mebel.kz`, Cloudflare Worker with protected static assets.

## Architecture and data

- The UI is a reviewed GitHub snapshot pinned to `24b40c2b423bc22870af31504a0063d69e378931`. Twelve approved Character Sheets are copied into `studio/assets/`. Draft screenplay bodies are not embedded.
- `studio/worker.js` validates the Cloudflare Access JWT signature, issuer, audience and expiration before **every** asset and API request. `wrangler.json` sets `run_worker_first: true`, `workers_dev: false`, and `preview_urls: false`. Do not deploy `studio/` as an unprotected Pages site.
- Google authenticates identity through the Access app `AI Serial Studio` (`f151ca99-d59f-4d88-ab78-b758fb380c1d`). The Worker then checks the dedicated KV allowlist `ai-serial-studio-allowlist` (`17e24b63ee644291903b20f532683eb0`). Only approved exact email addresses can see any site content.
- Owner `muriktl@gmail.com` alone may call `/api/access` to add/remove emails from the site. The owner cannot remove itself. No Cloudflare account API token is used in the Worker. KV changes may take a short time to propagate globally.
- The earlier reusable policy `AI Serial Studio — approved Google accounts` is not attached and no longer controls Studio access. It can be retired after release review.

## Remaining Google setup

The Cloudflare account currently has only One-Time PIN, not the Google identity provider. In Google Cloud create an OAuth Web application client with origin `https://winter-silence-e8b7.cloudflareaccess.com` and redirect `https://winter-silence-e8b7.cloudflareaccess.com/cdn-cgi/access/callback`. Add the client ID and secret **directly** in Cloudflare Zero Trust → Integrations → Identity providers → Google. Never place the client secret in Git or chat.

Then configure the Studio Access app to allow an authenticated Google identity (Google as its **only** IdP). The Worker allowlist remains the final per-email gate. The Access app currently has no policy, so it denies everyone. Do not attach an email-code provider or bypass policy.

## Release

Deploy the Worker and its `studio/` assets from this branch, bind the existing KV namespace, then attach the custom domain `studio.salamat-mebel.kz`. No DNS record exists yet. Keep workers.dev and preview routes disabled. Test signed-out and unapproved Google accounts on the root, an image and `/api/access`; all must be denied. Test an approved viewer (site only) and owner (site plus add/remove). Verify Android and desktop rendering, 12 images and pinned GitHub links.

Do not claim deployment or freshness until successful live checks. The static GitHub snapshot requires explicit regeneration after approved content changes.
