# AI Serial Studio deployment

Decision: EXTEND_EXISTING. Target: `studio.salamat-mebel.kz` on Cloudflare. This site is private to approved Google email addresses; the repository remains the source of truth.

## Architecture

- `studio/index.html` contains a reviewed snapshot of repository commit `24b40c2b423bc22870af31504a0063d69e378931`.
- Twelve approved master sheets are included under `studio/assets/`. Draft scripts are not embedded.
- `studio/worker.js` checks a signed Cloudflare Access JWT before serving **any** asset or API route. It checks the Access audience, issuer, signature, expiry, and owner email before allowing access management.
- `wrangler.json` uses `run_worker_first: true` and disables `workers.dev` and preview URLs. Deploy only after Google IdP and owner policy are active.
- Cloudflare Access app `AI Serial Studio`: `f151ca99-d59f-4d88-ab78-b758fb380c1d`; audience is set in Wrangler. Its policy list is currently empty, so access is denied.
- Reusable allow policy `AI Serial Studio — approved Google accounts`: `d93d489f-b277-47ec-96ad-0d722520bccd`; initial owner `muriktl@gmail.com`.

## Remaining one-time credentials

1. Create a Google OAuth **Web application** client. Authorized origin: `https://winter-silence-e8b7.cloudflareaccess.com`. Redirect URI: `https://winter-silence-e8b7.cloudflareaccess.com/cdn-cgi/access/callback`. Add it to Cloudflare Zero Trust as a Google identity provider. Do not put the client secret in Git or chat.
2. Restrict the Studio Access app to that Google IdP and attach the reusable allow policy. Do not attach a public/bypass rule.
3. Create a Cloudflare account-scoped API token with `Access: Apps and Policies Write`; bind it to this Worker only as the encrypted secret `CF_ACCESS_POLICY_TOKEN`. The connector currently lacks token-management permission. This permission is broader than a single policy; the Worker limits itself in code to the fixed policy ID, but token custody matters. Never put its value in the browser or repository.
4. Deploy the Worker plus static assets from this branch. Configure custom domain `studio.salamat-mebel.kz`. No DNS record currently exists. Do not enable an alternate public Pages URL.

## Owner workflow

Owner signs in with Google, opens **Доступ**, enters an exact Google email, and clicks **Разрешить**. The Worker checks the owner's signed Access identity and updates only the fixed reusable Cloudflare policy. A visitor with any other address receives no site access. Removing an email prevents future sign-ins; revoke existing application tokens for immediate termination if needed. The account policy, not a separate database, is the access source of truth.

## Release checks

- A signed-out request to the custom domain, assets, API and any alternate hostname must not return site content.
- The owner Google account can load images and add/remove a test address. A different allowed Google account can view, but cannot use the admin API. An unlisted account is denied.
- Confirm the expected commit, all 12 images, GitHub links, Android and desktop layout, and a successful deployment. No live URL is claimed until these pass.
- The embedded snapshot must be regenerated and reviewed after approved repository changes; no automatic freshness is claimed.
