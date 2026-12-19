# AI-SERIAL-LEMO-CP01

Five-second procedural teaser for episode 01 «Семь минут», built with the
official Lemo-Opuscar `80s Cel Anime` style and the existing Arman master asset.

## Re-run

Requirements: Node 20+, Python 3.11+, the Lemo-Opuscar library at
`C:\Projects\lemo-opuscar`, and the project-local `ffmpeg-static` dependency.

```powershell
pwsh -File .\build.ps1
```

The script renders 832×480 at 24 FPS, writes 120 JPEG frames, muxes procedural
WAV sound into H.264 MP4, exports first/middle/last PNG controls, and writes
`logs/`. It prepends the local `ffmpeg-static` binary to PATH; no system FFmpeg
installation is required.

## Deliverables

- `out/AI-SERIAL-LEMO-CP01.mp4`
- `out/controls/first.png`, `middle.png`, `last.png`
- `out/AI-SERIAL-LEMO-CP01.zip` is produced by the handoff step outside this
  project folder.
