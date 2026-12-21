# Colab CP-03B-R1 · production validation workflow
Harness² B2, EXTEND_EXISTING. Synthetic input only. Colab, one free T4, no Kaggle, C or VACE.
The original CP-03B notebook retained proof of two 49-frame MP4s; its temporary output ZIP was not recoverable from Google Drive. R1 does not use the old results as measurements.

1. Run the separate CPU probe and independently check SHA-256 through Drive.
2. In the R1 notebook run cells 1–3 in order. Use one T4. Repeat the Drive probe in this runtime before any weight download. Do not automatically re-run.
3. Generate profile B (832×480, 49 frames, 20 steps, 16 fps, 900 s each). Save cold seed 400 to a fresh private Drive subfolder; SHA and ffprobe readback plus required metadata gate warm seed 401.
4. Verify the Drive files and stop the GPU runtime. Preserve the executed notebook, logs, benchmark, checksums and MP4s in the final handoff.

CPU test: `python test_persist.py`. Rebuild exact notebook: `python build_r1.py`. The baseline directory pins the scripts carried from CP-03B; the sources directory contains the R1 runtime code.
The preflight Drive write/read SHA passed independently in the connector; this source checkpoint is not a claim that GPU output passed.
