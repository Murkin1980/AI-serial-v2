# AI Serial Studio — current release state

Decision: EXTEND_EXISTING. This folder remains a read-only, dependency-free static UI in PR #1.

## Data contract

`index.html` embeds a reviewed snapshot of the private repository at commit `24b40c2b423bc22870af31504a0063d69e378931` (15 November 2026). Character cards are included only when a production profile exists, explicitly says APPROVED VISUAL MASTER, and the master image exists at that commit. Links point to that immutable commit. Episode states distinguish the canonical pilot from canon concepts; a screenplay draft is only a linked private file. Missing video and shot artifacts are reported as unconfirmed, never given invented completion percentages.

This is a snapshot, not live sync. After approved material changes, regenerate and review the snapshot, then deploy successfully. The dashboard must show the new commit before claiming freshness.

## Security and deployment gate

The repository is private. GitHub blob URLs require a signed-in account with repository access; direct image rendering from those URLs is not a working public media solution. Do not publish this HTML to an open Pages URL: even names, roles, episode labels and file paths embedded in it become public. The existing Cloudflare account has other Pages and Workers resources, but no AI Serial Studio project. Do not reuse unrelated business sites or assume a production domain.

For an owner-only mobile site, configure Cloudflare Access on the entire deployment (including preview and static assets), test from a signed-out Android browser, then deploy the reviewed `studio/` output. A private repo and unguessable preview URL are not access controls. If an open expert demo is required, create an explicit owner-approved public allowlist and export only selected material into a separate build output. Never include unpublished scripts, working drafts, or private image bytes by default.

## Next implementation gates

- Add a build-time generator and CI deployment trigger after the access policy and publication allowlist are agreed; fail the build on unknown status or missing approved files.
- To render Character Sheets inside the UI, copy only explicitly cleared images into the protected build output. Keep their original file and commit links.
- Add scene-level shot manifests, storyboard, video, review and editing states when real artifacts exist. Large video should use the agreed external storage with immutable pointers in Git.
- Preserve the separate `development/WORKING_DRAFTS` promotion workflow; no UI action may silently write canon.

## Local review

Serve `studio/` with a static HTTP server or open `index.html`. Check narrow Android viewport and desktop, every pinned GitHub link, the embedded manifest's commit, and that no secrets or full private screenplay text are present. A successful local render is not a published release.

## Selected owner access (15 November 2026)

Target custom domain: `studio.salamat-mebel.kz` (the active Cloudflare zone is `salamat-mebel.kz`).

Owner selected Google-account sign-in through Cloudflare Access. The account currently has only a one-time-PIN identity provider; a Google IdP must be configured with an OAuth Web application client. Google OAuth authorized JavaScript origin: `https://winter-silence-e8b7.cloudflareaccess.com`; redirect URI: `https://winter-silence-e8b7.cloudflareaccess.com/cdn-cgi/access/callback`. Store the client secret only in Google/Cloudflare, never in Git or a chat message. Limit the Access allow policy to named owner emails (the existing MCC owner policy uses `muriktl@gmail.com`), then add other viewers explicitly.

Before uploading the private snapshot, protect the production `ai-serial-studio.pages.dev`, all preview/commit aliases and the custom hostname, or use an architecture that has no unprotected alternate origin. A protected custom hostname alone does not protect the Pages default URL. Test signed out, then test a permitted Google account and a non-permitted account. Do not claim the site is live until those checks pass.
