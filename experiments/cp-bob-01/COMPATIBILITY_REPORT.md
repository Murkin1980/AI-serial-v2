# Compatibility report — CP-BOB-01

Environment: Bob v1.0.2, Linux x86-64; Blender 4.3.2. Checks used the five delivered scene GLBs.

| Check | Result | Evidence / limit |
|---|---|---|
| Blender GLB import | PASS | All five scenes imported through Blender's glTF importer and saved as `.blend`. |
| Scale / axes | PASS for fixtures | Blender recovered the 1.8 × 0.6 × 2.4 m cabinet envelope and other Bob bounding boxes in metres. Bob is Z-up; glTF import preserved the intended world dimensions. |
| Materials | PASS, basic PBR | Named metallic-roughness materials survived GLB import. Bob's procedural shading/texture extras were not tested. |
| Normals | PASS for mesh shading data | Imported meshes had nonempty face geometry and normals; no custom split-normal fidelity claim. |
| Watertightness | PASS per intended solid part | Bob reported closed, manifold parts. Blender re-weld at 1e-5 m found zero non-manifold edges in imported parts. Multi-piece arrays are intentionally disconnected components within named parts. |
| Boolean operations | PASS | Bob `cut()` through-hole fixture: watertight, genus 1. Blender 4.3.2 Exact Boolean probe: closed mesh, zero non-manifold edges. GLB stores baked geometry, not editable Boolean history. |
| UV | NOT PRESENT | Imported scene meshes have zero UV layers. UV generation/unwrap was not tested; the project should not rely on Bob to provide UVs for texture painting. |
| Editing | PASS for mesh editing | `.blend` files open as named meshes/materials. Parametric editing requires the accompanying `.pipe` source; Boolean construction history is not retained by GLB. |
| Three.js pipeline | NOT VERIFIED | No Three.js/GLTFLoader runtime was found in the inspected AI-serial-v2 or KUPÉ main trees. Generic GLB compatibility does not prove integration in an absent project pipeline. |
| MCP and agent control | PARTIAL | Upstream `tools/mcp/test_mcp.py` passed all its checks against the pinned Bob binary. No live ChatGPT Work MCP connection or real LLM-driven tool session was available. |
| Batch generation | PASS | Bob CLI wrote five named scene GLBs in one batch. The MCP tests also exercised multiple scripts and variants. |

## Tested commands

```sh
bob eval --full --scene --out model.glb --render preview.png scene.pipe
BOB=/absolute/path/to/bob python3 tools/mcp/test_mcp.py
python3 run_benchmark.py
```

## Important geometry caveats

The Blender cases use the same primitive dimensions and component placements as the Bob sources. Blender and Bob triangulate meshes differently, so polygon counts and bytes need not match. The custom objects are low-poly fixtures and are not evidence of historical approval or production-ready furniture construction.
