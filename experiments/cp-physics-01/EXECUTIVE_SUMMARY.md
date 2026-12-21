# AI SERIAL — CP-PHYSICS-01

**Status: PARTIAL**  
**MPE decision: EXPERIMENT**  
**Environment date: 2026-12-21**

Physika 0.3.0 standalone wheel installed with uv and ran real CPU rigid-body simulations. Physika bundles Jolt 5.7.0 (upstream NOTICE). Blender available in the execution environment is 4.3.2; the Physika Blender extension manifest requires 4.5.0+, and `physika doctor --json` reports this exact version blocker.

## Measured benchmark

Common nominal profile: 32 frames at 16 FPS, gravity (0,0,-9.81), 4 substeps, 10 iterations, 1 kg cubes, friction 0.5, restitution 0. No render time included.

| Bodies | Physika solver reported | Physika full bake/write | Bullet frame evaluation | Bullet transform output | Approx. solver ratio |
|---:|---:|---:|---:|---:|---:|
| 100 | 0.0171 s | 0.1111 s | 0.0543 s | 0.0155 s | 3.17× |
| 1000 | 0.1756 s | 0.2878 s | 1.1467 s | 0.2171 s | 6.53× |

Physika solver time is from its JSON engine report; Bullet frame evaluation is wall time. Full measured pipeline time is 0.1111 s Physika vs 0.0698 s Bullet at 100 bodies, and 0.2878 s vs 1.3637 s at 1000 bodies. These timings are indicative, not a production speedup claim. No inter-engine trajectory equivalence check was run.

Two Physika takes per size had matching hashes for all 32 piece-state frames. The 1000-body solve times varied from 0.1756 s to 0.2058 s with identical output hashes.

## Not completed

No Blender 4.5+ runtime was available. Therefore no Blender add-on/Director compatibility run, car collision demo, paired 160-frame MP4s, RGB/Depth renders, Wan VACE handoff, or complete acceptance ZIP. No GPU or Kaggle quota was used. No AI Serial source code was changed.

Upstream source/docs inspected: Physika README, Python/Blender guides, extension manifest, engine NOTICE and CMake/source declarations. Engine is MIT or Apache-2.0; Blender add-on GPL-3.0-or-later; Jolt MIT. Rigid fracture and glass shards exist; soft-body metal crumpling and vehicle dynamics are not confirmed/supported by the reviewed interface. Standalone USD/Alembic export is documented but not tested.

See local workspace directory `CP-PHYSICS-01/` for scripts, actual `.vsim` takes, Blender scenes, transform CSVs, logs and detailed reports. Those binary/local artifacts are not uploaded by this summary commit.

