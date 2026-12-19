# AI SERIAL — LEMO-OPUSCAR CP-01 TREATMENT

**Disposition:** REUSE_COMPONENT
**Style:** Lemo-Opuscar — 80s Cel Anime (`cel-anime-80s`)
**Runtime:** 5.000 s / 120 frames / 24 FPS
**Canvas:** 832×480
**Language:** Russian on-screen title; no generated voice

## Canon lock

This teaser is a compressed visual development of approved scene E01-S006 from
episode 01, «Семь минут». Arman Seitov remains a 29-year-old journalist from
Almaty. His approved master sheet is used as an immutable reference asset. No
new biography, costume, family detail, logo or political claim is introduced.

## Three candidate structures

1. **Full wake-up beat:** phone rings, hand reaches, Arman answers, three lines
   of dialogue, then title. This is canonically complete but too dense for five
   seconds without voice generation.
2. **Signal-to-face:** phone pulse in darkness, camera pushes through the room
   to Arman's approved face, the final word lands as his eyes open, title cuts
   on the reaction. This preserves the dramatic turn and works without a model.
3. **Cause-chain montage:** phone, document, clock, face, title in five rapid
   inserts. It reflects the series theme but makes Arman too small and loses
   the first-character introduction.

## Chosen structure: signal-to-face

| Time | Frames | Picture | Sound |
|---|---:|---|---|
| 0.00–0.85 | 0–20 | Dark Almaty bedroom; phone pulse; slow lateral parallax | low room tone, two muted phone pulses |
| 0.85–2.45 | 21–58 | Camera push toward an unchanged crop of FACE MASTER; cyan phone light and warm rim | filtered ring, small breath-like swell |
| 2.45–3.75 | 59–90 | Pull back to BODY MASTER crop; messenger bag and graphite jacket resolve; one light band sweeps across the held cel | ring stops, low impact and tape thunk |
| 3.75–5.00 | 91–119 | Freeze on Arman silhouette, chrome title «СЕМЬ МИНУТ», CRT/tape treatment | short synth-brass title hit, room tone tails |

The camera is smooth on every frame. Character exposure is held/stepped at
12 FPS, while light, CRT scanlines and camera motion remain at 24 FPS. All
animation is deterministic and procedural; no generative model, stock footage,
paid API, Kaggle or external voice service is used.

## Style compliance

- Painted background layers: window glow, blue room, warm desk plate.
- Cel/reference layer: approved Arman master crop with hard graphic treatment;
  the source pixels are not altered or regenerated.
- Light: cyan phone glow, warm rim, restrained halation.
- Tape: scanlines, chroma offset, vignette and deterministic noise.
- Title: chrome gradient with dark/neon outline and a single glint.

## Production constraint

The reference sheet is copied byte-for-byte into `assets/` only to make the
film project self-contained. Its SHA-256 is recorded in `CREDITS.md`; the
repository master file remains untouched.
