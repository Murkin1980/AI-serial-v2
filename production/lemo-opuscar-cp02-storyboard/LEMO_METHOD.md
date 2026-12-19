# CP-LEMO-02 — LEMO-OPUSCAR METHOD REVIEW

## Findings from the official `cel-anime-80s` source

- `cel.js` provides reusable hard-edged cel fills, automatic shadow/highlight
  offsets, coloured outlines, ribbons, flutter and deterministic seeded noise.
- `head80.js` is a procedural head rig: separate face geometry, eyes, brows,
  lashes, mouth shapes, hair locks and three views. Expressions are discrete
  drawings; blinks and lip shapes are intentionally held on threes/eights.
- `bg.js` builds painted plates once, then slides them as multiplane layers;
  reflections and emissive plates stay paired with the colour plate.
- `fx.js` supplies rain, speed lines, flares, lamp glow and trails.
- `post.js` is a WebGL tape/CRT pass with separate scene/glow canvases,
  deterministic chroma bleed, scanlines, grille, phosphor glow, vignette and
  tracking noise.
- The demo timeline rounds to 24 FPS, while character drawings step at 12/8
  FPS. Camera/light remain smooth on ones.

## Recommended use for AI Serial

1. **Storyboard and asset gate first.** Lock ENV-01/02/03, aide, driver,
   producer and hero props before animation.
2. **For human performance:** adapt the procedural `head80.js` idea into a
   dedicated Arman head rig or use the existing Blender control rig for staging;
   do not crop a photographic master into a moving body.
3. **For environments:** paint a reusable ENV plate and matching emissive plate;
   use camera moves and prop inserts rather than regenerating the room per shot.
4. **For the first five seconds:** use a multiplane crane-down → rear-seat
   insert chain. Animate the folder/phone/watch as props with exact screen-space
   continuity; keep the aide mostly held.
5. **For E01-S006:** reuse the provisional Blender control frames only as
   blocking evidence. Full scene rendering remains blocked until ENV-04
   reconciliation is accepted.

## Explicit non-reuse from CP-LEMO-01

CP-LEMO-01 used crops of the master-sheet head/body for a finished teaser. That
method is not used here as the character animation method. This package contains
reference boards and existing approved images only; it starts no final render
and does not claim a new character rig.
