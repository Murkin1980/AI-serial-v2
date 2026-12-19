# CP-LEMO-01 — PERFORMANCE AND QA REPORT

## Output validation

- MP4: `out/AI-SERIAL-LEMO-CP01.mp4`
- Duration: 5.00 s
- Video: H.264 High, progressive, 832×480, 24 FPS, 120 frames
- Audio: AAC LC, 44.1 kHz stereo
- Render stage: 120 frames completed in about 3 s
- End-to-end build: 7.53 s on the validation run
- Output size: 273,784 bytes
- Black-frame scan: no unintended blank frame reported

## Visual review

- `out/controls/first.png`: cold bedroom plate and phone pulse are present.
- `out/controls/middle.png`: Arman's approved face crop is visible with the
  original hair, eye shape and restrained expression.
- `out/controls/last.png`: title reads «СЕМЬ МИНУТ»; body crop retains graphite
  jacket and diagonal messenger bag.
- Motion is a smooth camera interpolation at 24 FPS; the character/reference
  exposure is intentionally held/stepped for the cel-anime grammar.
- No generative model, stock asset, Kaggle job or paid API was used.

## Resource sampling

The 100 ms sampler recorded the tracked Node/FFmpeg/headless-Chromium working
set during a full rebuild. Peak tracked working set was 970.7 MB. Windows' CPU
performance-counter object was unavailable on this host, so no fabricated CPU
percentage is reported. `nvidia-smi` was unavailable; GPU load could not be
observed and is reported as unavailable. Raw sample: `logs/resource-sample.txt`.

## Reproducibility

`build.ps1` copies the approved reference byte-for-byte, hashes it, renders with
the official Lemo-Opuscar core, synthesizes audio in `mix.py`, muxes with the
project-local encoder, and exports the three control PNGs. Logs and the source
tree are included in the handoff archive.
