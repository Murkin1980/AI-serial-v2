# CP-LEMO-01 — CREDITS AND LICENCE EVIDENCE

- **Lemo-Opuscar:** `https://github.com/lemomo-ai/lemo-opuscar`, style
  `styles/cel-anime-80s/`. User-film output is permitted by the upstream
  licence. Attribution retained here: “Lemo-Opuscar by Lemomo (LemoLab)”.
- **Lemo-Opuscar licence:** upstream code MIT; guides/style docs CC BY-NC 4.0;
  user films and project code follow the terms in the upstream `LICENSE`.
- **Arman master reference:** `production/characters/arman_seitov/ARMAN_SEITOV_MASTER_CHARACTER_SHEET.jpg`, existing AI Serial approved asset;
  copied unchanged to `assets/ARMAN_SEITOV_MASTER_CHARACTER_SHEET.jpg`.
- **Generated media:** no external images, stock footage, model, voice service,
  paid API, Kaggle job or third-party sound recording. Foley and title tone are
  synthesized by `mix.py`.
- **Font:** browser/system sans stack only; no external font asset is bundled.
- **Local encoder:** `ffmpeg-static` 5.3.0 is declared in `package.json` for a
  reproducible local H.264 encoder. Its bundled notice is copied to
  `LICENSES/ffmpeg-static.txt`; no system FFmpeg installation is assumed.

## Integrity

The copied master reference hash is written to `logs/reference-sha256.txt` by
`build.ps1` before rendering. The original repository asset is not edited.
