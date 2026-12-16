# E01-S006 — CP5.12 preliminary validation report

Status: `PARTIAL / BLOCKED_FOR_FULL_RENDER`

## Recovery and contract reconciliation

- AI Serial source recovered from `arena/0e41102b-ai-serial-v2` at `e99ce61fa459ee4fec01d87031b657f22bb55c37`.
- Blender Director pinned runtime verified at `442716a8343a9811f4bb20feaf9b28180200fe9c`.
- Working branch: `codex/pilot-scene-e01-s006`.
- Existing Arena job remains the source contract; its old 10-second fixture is not duplicated or mutated.
- Motion Library, Camera Library, Character Rig, Pose/Projection and recovery behavior are reused through a local scene adapter.
- `production_gate.enabled` remains false. No Production, GPU job, Kaggle, Wan/VACE or paid API was used.

## Canon and assets

The approved scene is unchanged: three segments, 8 s + 14 s + 8 s, 480 frames at 16 FPS. The approved Arman master exists and is used only as an identity reference. No approved Arman 3D model was present, so the scene uses an explicit `NEUTRAL_PROXY_RIG`.

ENV-04 is not yet available: `ENV-04_BEDROOM_MASTER.png` and `ENV-04_BEDROOM_REVERSE.png` are pending. Bedroom geometry and furniture positions are therefore provisional and parameterized. Full render is intentionally blocked until reference reconciliation.

## Control-frame gate

Representative frames rendered with Blender 4.5.17 LTS at 832×480, 16 FPS:

| Segment | Frame | Motion | Camera | Outputs |
|---|---:|---|---|---|
| SH01 | 64 | idle | close_up | RGB, Depth, Normal, Pose, Projection |
| SH02 | 240 | sit_down | medium_shot | RGB, Depth, Normal, Pose, Projection |
| SH03 | 416 | look_at | dolly_in | RGB, Depth, Normal, Pose, Projection |

Checks passed: frame IDs are unique and in the approved segment ranges; RGB is 832×480 PNG; Depth and Normal EXR files are non-empty; Pose and Projection JSON files parse; manifest SHA-256 records match; camera clearance has no reported errors; Blender saved the provisional BLEND.

The frames are suitable for provisional blocking review only. They do not certify final likeness, environment fidelity, lip-sync, or Wan/VACE compatibility.

## Render decision

Full 480-frame / 30-second preview: `NOT RUN — BLOCKED_UNTIL_ENV04_RECONCILIATION`.

MP4: `NOT CREATED` because the owner explicitly required environment reconciliation before finalizing the full scene render.

Next gate: add both ENV-04 references, reconcile the parameterized room and camera side, rerun the three control frames, obtain owner acceptance, then benchmark and render segments with recovery checkpoints.
