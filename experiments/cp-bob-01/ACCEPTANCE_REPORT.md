# AI SERIAL — CP-BOB-01

**MPE decision:** `EXPERIMENT`  
**Status:** `PARTIAL` — real Bob execution, five models, 100 paired measurements and compatibility checks completed; historical production accuracy and the author's full benchmark remain unverified.  
**Budget:** $0  
**Branch:** `experiment/cp-bob-01` (branched from AI-serial-v2 `main`, which was not changed)

## Results produced

Bob v1.0.2 was run on Linux x86-64 after its release digest matched GitHub's published SHA-256. Five `.pipe` sources generated five scene GLBs and five PNG previews. Each Bob part reported `watertight=true`, zero boundary edges and zero non-manifold edges. All five GLBs imported into Blender 4.3.2 and were saved as editable `.blend` scenes.

The cabinet has a 1,800 × 600 × 2,400 mm envelope. The fixture includes 16 mm carcass panels, a 5 mm back, a 100 mm plinth, two sliding door placeholders, two shelves, a rail and two drawer boxes. The checked KUPÉ reference describes this cabinet as a preliminary example, not a production drawing. The door panels do not encode the ALUTECH BY 0005 profile or confirmed track clearances.

The five-asset/ten-repeat table and all 100 raw samples are in `BENCHMARK.csv` and `BENCHMARK.json`. The Blender counterpart scripts follow the same primitive dimensions and placements, but triangulation differs and the two outputs are not vertex-identical meshes. All ten repeated GLBs per engine and case had one unique SHA-256, so each implementation was byte-stable in this environment.

| Asset | Model ms Bob / Blender | Export ms Bob / Blender | Full process ms Bob / Blender | Peak RSS MiB Bob / Blender |
|---|---:|---:|---:|---:|
| Soviet five-storey | 2.33 / 6.43 | 0.46 / 235.16 | 4 / 1513 | 13.1 / 233.2 |
| Astana bus stop | 0.47 / 4.07 | 0.21 / 241.71 | 1 / 1442 | 13.1 / 222.1 |
| Street lamp | 0.53 / 3.54 | 0.28 / 214.90 | 2 / 1379 | 13.1 / 225.5 |
| CRT television | 0.53 / 4.19 | 0.19 / 217.22 | 1 / 1416 | 13.4 / 228.6 |
| KUPÉ cabinet | 1.09 / 5.99 | 0.33 / 238.98 | 2 / 1436 | 13.4 / 218.3 |

The 10-run min–max ranges for every measurement are in `BENCHMARK.json`; `BENCHMARK.csv` carries each sample. These timings apply to the small fixture scenes and this container. They are not a general performance claim for complex scene assembly or final rendering.

## Benchmark boundaries

The upstream `bench/blender_bench.py` was inspected and attempted. It requires the Sculta executable at `SCULTA` plus its matching `bench/tasks.py` source, and documents Blender 4.0.2. This environment has Blender 4.3.2 and no Sculta binary or Rust toolchain. The upstream command therefore did not run. Its published 31-part aggregate is not represented as a local reproduction here.

The custom run measures fresh-process launches with the environment's file cache already warm; the first sample is not a controlled cold-cache start. `model_ms` is Bob's internal `eval_ms` or Blender's timer around geometry construction. Bob's `elapsed_ms - eval_ms` and Blender's explicit export timer are reported separately as export time. Full wall time includes process startup. RAM uses child-process `wait4` peak RSS.

## Historical evidence

The CP-HISTORICAL-01B report and ENV-02 pack were read. They leave the exact 2000 bridge, road furniture and building façades unverified and prohibit depicting modern Karotkel geometry as a 2000 asset. The visual-library ZIP in the source branch matches its GitHub blob SHA but is structurally incomplete: 11 local ZIP headers, no central directory or end record. The single recoverable Astana image is marked `UNKNOWN_NO_REUSE` and is not used as a production visual reference or included in this handoff. The building, bus stop and lamp are schematic test assets, not historically approved masters.

## Practical assessment

- **AI Serial / Blender Director:** useful for quick, named, deterministic blockout assets and repeatable CPU batch generation. No final visual quality or historical fidelity is established.
- **KUPÉ:** useful for fast nominal envelope and layout fixtures. It does not replace approved OBJ modules, a production cut list, profile-specific door geometry or manufacturing checks.
- **Furniture Agent / Three.js:** no Three.js application was present in the inspected AI-serial-v2 and KUPÉ main trees. GLB was not loaded in the project's runtime.
- **MPE / agent use:** Bob's stdio MCP test suite passed, including tools/list, eval, render and batch cases. This validates the server protocol locally; it is not a live ChatGPT Work model session. Batch CLI produced all five requested scene files.

No Blender replacement, architecture change, merge or deploy was performed. Keep Bob experimental; a production adoption decision requires a historical reference set that can be opened, a full upstream benchmark on a matched toolchain, and integration against the actual Three.js runtime if that remains a target.
