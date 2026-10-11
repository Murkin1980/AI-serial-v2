# Studio deployment decision — public expert demo

Decision: EXTEND_EXISTING, no new GitHub repository.

## Two separate surfaces
1. **Public read-only demo:** `studio/` — open to invited experts by ordinary URL, without login. The URL may be forwarded or indexed, so treat everything included as public.
2. **Private editorial source:** main repository files (screenplays, brainstorm drafts, working assets, memory graph); never served by the public site without explicit selection and review.

## Cloudflare
Use Cloudflare Pages (or Worker static assets) connected to existing `AI-serial-v2` repository.
- Root: `studio`
- Build command: none
- Output: `.`
- Preview branch: `feature/ai-serial-studio-scaffold`
- No Cloudflare Access on the **public demo**, per project-owner preference.
- Avoid deploying entire repository as web root. Publish only reviewed assets in `studio/`.
- Domain is undecided. Production deployment is separate from GitHub PR and requires configured Cloudflare project.

## Publish checklist
- Public content allowlist: project introduction, season overview, approved public synopses, explicitly approved character cards, selected storyboard samples, and historical branching concept.
- Do not expose full scripts, unpublished ideas, private comments, source markdown or raw memory graph by default.
- Review metadata, thumbnails, assets, paths and client-side JavaScript for leaks.
- No GitHub tokens, internal URLs or private source paths accessible through client-side requests.
- Validate public site from signed-out mobile browser.
- Optional expert feedback: start with a public contact channel or form only after spam/privacy safeguards; do not expose write APIs for canon.
- Publish content from approved snapshots, not automatic raw GitHub synchronization.

Current scaffold: static navigation prototype with sample/placeholder cards; no database and no actual feedback collection.
