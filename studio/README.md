# AI Serial Studio — scaffold

Status: EXPERIMENT / UI SCAFFOLD. Decision: EXTEND_EXISTING.

Private editorial workspace for AI Serial, maintained in the existing `AI-serial-v2` repository. This folder is an isolated static, dependency-free prototype. It does **not** write canon or store authoritative scripts.

## Run locally
Open `studio/index.html` in a modern browser, or serve the folder with `python -m http.server 8000 -d studio`.

## Sections
- Overview / season and episode cards
- Screenplays and scenes
- Storyboards (placeholder frames)
- Characters
- Branching historical timeline
- Memory graph
- Visual references
- Brainstorm inbox

## Content contract
- Source of truth: `../AI_SERIAL_BIBLE.md` and `../SEASON_01_CONCEPT.md`, relevant episode scripts and docs.
- Identity and relationships: `../memory_graph/entities.json`, `../memory_graph/relations.json`.
- Draft content may never silently promote to CANON.
- Stage 1 is read-only demonstration and uses a small embedded manifest; it must not be confused with live repo synchronization.
- Later content adapter may import GitHub Markdown/JSON during build into a static manifest; writes require an explicit editorial workflow, review, and permission gate.
- No secrets or personal data in static bundles.

## Cloudflare
**No new repository required.** Use a Cloudflare Pages project (or Worker static assets) tied to this existing GitHub repository, project root `studio`, output directory `.`, no build command (static HTML). For preview from this branch, configure branch preview deployments; do not enable public production deployment with unreleased materials until access control is verified. Repository privacy does not make a deployed URL private. Prefer Cloudflare Access at the site edge before uploading scripts/visuals.

## Acceptance before deploy
- Mobile readability >= 16px body, accessible navigation
- No credentials or draft scripts exposed publicly
- Access control verified using a signed-out browser
- Draft/CANON states explicitly shown
- Preview smoke tests on mobile/desktop
