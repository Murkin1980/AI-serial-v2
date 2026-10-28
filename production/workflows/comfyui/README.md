# ComfyUI Production Workflows

**Status:** PRODUCTION PIPELINE

ComfyUI is the orchestration layer between approved visual assets, Blender rough previs, control extraction and video generation.

## Standard routing

### Simple
```
approved refs → ComfyUI → video model → review
```

### Complex
```
approved refs
+ Blender rough previs
→ depth / pose / edges / normals / masks / motion reference
→ ComfyUI
→ video model
→ review
```

## Git rule

Every workflow used for an approved take must be committed as JSON or otherwise reproducibly represented in this directory.

Do not overwrite a workflow that produced an approved take without versioning it.

## Minimum metadata

Each approved take should point to:
- workflow file;
- workflow commit;
- source asset paths;
- previs path if used;
- model + model version;
- generation ID;
- prompt;
- seed if available;
- output take path.
