# Studio deployment decision

Decision: EXTEND_EXISTING, no new GitHub repository.

Suggested deployment: Cloudflare Pages preview project from the existing `AI-serial-v2` repo.
- Root directory: `studio`
- Build command: blank / none
- Output directory: `.` (static files in root)
- Preview branch: `feature/ai-serial-studio-scaffold`
- Production: DO NOT enable until material confidentiality review and Cloudflare Access protection are configured.

Security gate:
1. Private GitHub repository is **not** access control for a Cloudflare Pages URL.
2. Do not bundle unpublished scripts or character assets until authentication and access rules are tested from signed-out sessions.
3. Never put GitHub write tokens in browser JavaScript.
4. Production writes require backend permissions and human review, never a front-end-only API key.

The current scaffold is a safe static read-only demo using public-to-project facts and placeholder content, not an editorial CMS.
