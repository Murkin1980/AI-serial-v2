# CP-BOB-01 handoff

**Decision:** EXPERIMENT  
**Status:** PARTIAL  
**Working branch:** `https://github.com/Murkin1980/AI-serial-v2/tree/experiment/cp-bob-01`  
**Results directory:** `experiments/cp-bob-01/`

## Contents

- `scenes/*.pipe` — five Bob scene sources, including the cabinet fixture.
- `blender_case.py` — same-dimension Blender geometry cases for comparison.
- `models/*.glb`, `previews/*.png`, `editable/*.blend` — delivered meshes, previews and Blender scenes.
- `BENCHMARK.json`, `BENCHMARK.csv` — 10 samples per engine for each of five geometries, medians, ranges and raw records.
- `COMPATIBILITY_REPORT.md`, `ACCEPTANCE_REPORT.md` — findings and limits.
- `logs/` — Bob model output, Blender import, batch and MCP test logs.
- `SHA256SUMS` — hashes of handoff files.

## Reproduction

Use Bob release `v1.0.2`, Linux x86-64. Expected binary SHA-256:

`052839be3beac0a58e55f1e5ab971eaac10d49d6c1c9f2dffc4448f7409ce711`

Run `python3 run_benchmark.py` from the result directory with Blender 4.3.2, Python 3 and `psutil` installed. The official Bob benchmark needs the matching Sculta executable and its source tree; see `ACCEPTANCE_REPORT.md`.

No main update, merge, deployment or production integration was performed.
