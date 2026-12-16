# CODEX HANDOFF — Blender Director Integration for Pilot «Семь минут»

**Checkpoint:** CP-D05 — Blender Director integration  
**Executor:** Arena  
**Date:** 2026-12-16  
**Repository:** `Murkin1980/AI-serial-v2` (this repo) ↔ `Murkin1980/murat-project-engineer` (Blender Director skill)

---

## 1. Blender Director Skill — reviewed state

| Item | Value |
|---|---|
| Skill location | `skills/blender-director/` in `Murkin1980/murat-project-engineer` |
| Branch reviewed | `arena/2497787f-murat-project-engineer` |
| Local validation branch | `codex/blender-director-local-validation` |
| Validated HEAD | `5724f1732fa7d76ac748b38bf82cbdc28c38035e` |
| Contract schema | `skills/blender-director/schemas/job.schema.json` (JSON Schema Draft 2020-12) |
| Runtime validator | `scripts/validate_job.py` (dependency-free semantic preflight) |
| Working config | Blender 4.5.17 LTS; FFmpeg 9.1; 832×480; 16 FPS; RGB + Depth; per-frame export; JSON contracts; manifest; SHA-256 recovery |
| Local validation | CP5 PASS — Smoke, recovery, Preview (160/160 frames, 119.74 s), MP4 assembly (libx264, 346,401 bytes) on Blender 4.5.17 LTS + FFmpeg 9.1 |
| Skill status | `experimental`; `PRODUCTION` profile disabled by default |

**Key contract constraints (job.schema.json):**

- `scene.characters`: exactly **two** objects, `kind: GENERIC_PLACEHOLDER`, with explicit `color_hex` and `origin`. **No external model/character asset accepted.**
- `scene.cameras`: exactly three IDs — `wide`, `two-shot`, `close-up`.
- `camera_cuts` must cover the full rendered timeline contiguously.
- `timeline.duration_seconds`: 10–15 s. `PREVIEW` = 832×480 @ 16 FPS, all frames. `SMOKE` = 640×360 @ 16 FPS, control frames only. `PRODUCTION` = 1920×1080 @ 24 FPS, requires benchmark + approval (disabled here).
- `render.passes`: RGB + DEPTH required; NORMAL optional and experimental. **No pose, flow, mask, or Cryptomatte pass is claimed.**
- `output.root`: relative path only. `resume`: enabled + SHA-256 verification required.
- `source_refs`: project/scene/authorization references — do not embed private canon text.

## 2. Production jobs prepared (in this repo)

`BLENDER_PRODUCTION_JOBS.json` — 4 jobs, all validated against the real `validate_job.py`:

| Job | Profile | Purpose |
|---|---|---|
| `e01-s006-arman-wakes-previs-001` | PREVIEW | First production scene (CP-D06) — blocking previs: close-up → two-shot → close-up beats |
| `e01-s002-accident-previs-001` | PREVIEW | Complex shot — accident: vehicle positions, braking, collision, camera path |
| `e01-s036-s041-cec-square-previs-001` | PREVIEW | Complex sequence — CEC square: spatial layout, police line, crowd zones, escalation |
| `ai-serial-smoke-validation-001` | SMOKE | Pipeline smoke test on target machine before Preview |

All jobs use `output_class: APPROVED_PREVIS` (except smoke = `SYNTHETIC_TEST`), `production_gate.enabled: false`, and `source_refs` pointing to the approved pilot canon + breakdown + shot list.

## 3. Codex parallel work — do NOT duplicate

| Component | Owner | Handoff note |
|---|---|---|
| **Motion Library** | Codex | Character/object motion library. The Blender fixture currently uses procedurally keyframed motion; Motion Library is required for scripted, reusable motion. |
| **Camera Library** | Codex | Camera library. The contract currently has exactly 3 fixed cameras (wide/two-shot/close-up); Camera Library is required for arbitrary director camera moves (tracking, dolly, pan, tilt). |
| **Character Rig** | Codex | Character rig. The contract accepts only two generic placeholders; Character Rig is required before real AI-serial characters can be placed in previs. |

## 4. Dependencies not yet implemented (blocked on Codex)

These capabilities are required by the pilot but are **not yet implemented** in the Blender Director contract. They are marked as dependencies — no parallel implementation by Arena.

1. **Real character models in Blender** — the contract accepts exactly two `GENERIC_PLACEHOLDER` characters. Until Character Rig (Codex) is ready, Blender previs uses placeholders; final visuals come from video generation with approved character masters.
2. **Real environment masters in Blender** — the contract builds a procedural room. Environment masters (watercolor/painterly refs from CP-D04) are not integrated into Blender; they are used in video generation and ComfyUI routing.
3. **Motion Library integration** — procedurally keyframed fixture motion is sufficient for blocking previs, but scripted motion needs Motion Library (Codex).
4. **Camera Library integration** — arbitrary director camera moves (tracking, dolly, pan, tilt from the shot list) need Camera Library (Codex); the contract's 3 fixed cameras are used for previs blocking only.
5. **Pose pass** — the contract has RGB + DEPTH (+ optional NORMAL). **Pose is NOT claimed.** Video generation contracts (CP-D07) reference Pose only if later confirmed; it is not a current dependency for the first production scene.
6. **Dialogue/lipsync** — not in the Blender contract; audio and dialogue are post-production.

## 5. Boundary rules

- Blender Director remains a **local, repository-local, opt-in** skill. No global installation, no MCP, no network listeners, no paid API, no GPU.
- `PRODUCTION` profile is **disabled** in all prepared jobs. A real local benchmark + explicit approval is required before any Production run.
- Blender previs output is a **derived visual artifact, never canon**. The owning source/storyboard (AI-serial-v2 canon) remains authoritative.
- The synthetic fixture characters are **not** representations of AI-serial characters. Final visual identity comes from approved character masters in video generation.
- No Wan/VACE/Kaggle inference is triggered by this handoff. Sikosh runs a separate Kaggle experiment; Arena does not launch GPU or duplicate Sikosh tasks.

## 6. Recommended Codex sequencing

1. **First:** complete the CP5-validated pipeline run on the target machine with `ai-serial-smoke-validation-001` (SMOKE) to confirm toolchain.
2. **Then:** run `e01-s006-arman-wakes-previs-001` (PREVIEW) — first production scene blocking previs.
3. **Parallel:** advance **Character Rig** → integrate real character placeholders into previs; advance **Motion Library** → replace keyframed fixture motion; advance **Camera Library** → enable director camera moves.
4. **After integration:** re-validate jobs against the updated contract; do not break existing schema compatibility.

## 7. Artifacts

- `BLENDER_PRODUCTION_JOBS.json` — prepared jobs (validated).
- `PRODUCTION_ASSET_REGISTRY.json` — character/environment/prop/vehicle status (CP-D04).
- `PILOT_SCRIPT_BREAKDOWN.json` — scene/action-episode/shot/segment breakdown (CP-D02).
- `PILOT_DIRECTOR_SHOT_LIST.json` / `.md` — shot list with 180°/eyeline/continuity controls (CP-D03).
