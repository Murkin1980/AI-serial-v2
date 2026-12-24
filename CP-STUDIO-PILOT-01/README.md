# CP-STUDIO-PILOT-01 — production handoff

This package validates the smallest real production loop for **AI Serial / Episode 01 — Seven Minutes**.

## Classification

The MP4 is a **storyboard animatic**, not character animation and not a finished scene. It uses five authored storyboard panels with timed cuts, a simple camera push, and an original production slate. No generated video or paid API was used.

## Selected scene

`E01-S006 — Арман просыпается`, Алматы, 08:09. The scene is taken from the canonical scene map and teaser sheets. Canonical character source: `production/characters/arman_seitov/CHARACTER.md` and its master sheet. The storyboard keeps the approved action and dialogue: «Он уходит.» / «Кто?» / «Президент.»

## Reproduction

```bash
bash scripts/build_animatic.sh
bash scripts/verify.sh
```

The build is deterministic from the SVG panels and writes `artifacts/E01-S006-storyboard-animatic.mp4`.

## Evidence

- `storyboard/` — five storyboard panels and shot manifest.
- `director-log/` — decisions, takes and review status.
- `metadata/` — source pins, measurements and SHA-256 manifest.
- `artifacts/` — generated MP4 preview.
- `scripts/` — reproducible build and verification scripts.

