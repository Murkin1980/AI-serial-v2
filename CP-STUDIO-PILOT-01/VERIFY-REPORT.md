# CP-STUDIO-PILOT-01 — Verify report

## Result

**PARTIAL**

## Directly verified

- The selected scene exists in the canonical `SCENE_MAP.md` and is described in the teaser production sheets.
- The package contains a five-shot manifest with explicit take selections.
- The director log records the selection rationale and separates creative approval from technical checks.
- `scripts/build_animatic.sh` creates an MP4 from the authored panels.
- `scripts/verify.sh` confirms required files, extracts MP4 metadata with `ffprobe`, writes SHA-256 checksums and verifies duration.
- The MP4 is classified as a storyboard animatic, not full animation.

## Not verified in this execution

- Live access/authentication at `ai.salamat-mebel.kz` or `studio.salamat-mebel.kz`.
- Blender Director, ComfyUI, Bob, Physika/Jolt, Character Face and Wan VACE execution.
- HyperFrames was checked against its official repository: Apache-2.0 and local HTML/CSS/JS → deterministic MP4 via FFmpeg; it was not integrated because the current FFmpeg animatic script already satisfies this pilot without a new dependency. Pimenov Music Video Studio could not be inspected: `pmenov.ai` returned `ERR_HTTP2_PROTOCOL_ERROR` in the available browser, so its journal/take workflow remains NOT_CHECKED.
- Independent recovery by a separate session was not performed; this package includes a locator below.

## Locator prompt for independent recovery

Open `Murkin1980/AI-serial-v2`, branch `experiment/cp-studio-pilot-01`. Read `CP-STUDIO-PILOT-01/README.md`, `storyboard/shot-manifest.json`, `director-log/E01-S006-director-log.md`, `metadata/source-pins.md` and `VERIFY-REPORT.md`. Re-run `bash CP-STUDIO-PILOT-01/scripts/build_animatic.sh` and `bash CP-STUDIO-PILOT-01/scripts/verify.sh`; compare the resulting MP4 and SHA-256 manifest with the branch artifacts. Report any mismatch without changing `main`.
