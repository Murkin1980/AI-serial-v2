# AI SERIAL — CP-LEMO-02 STORYBOARD

**Status:** STORYBOARD / CANONICAL VISUAL DEVELOPMENT ONLY  
**MPE disposition:** EXTEND_EXISTING  
**Branch:** `experiment/lemo-opuscar-cp01`  
**Episode:** E01 «Семь минут»  
**Coverage:** first 30 seconds, E01-S001–E01-S006  
**Animation:** deliberately not started; owner approval required first

This package extends the existing AI Serial production line. It does not create
a repository, alter `main`, change the approved screenplay, or modify any
master character model.

## What exists and what is provisional

- A complete first-30-second storyboard was not present in the repository.
- E01-S006 already has a provisional Blender control storyboard and three RGB
  control frames. It is reused here, with its original `PARTIAL / BLOCKED`
  status preserved.
- ENV-04 bedroom master exists in the pilot worktree and is copied unchanged
  into `references/` for this review package.
- E01-S001–E01-S005 have approved scene sheets but no approved final environment
  frames. Their panels are real reference montages, explicitly marked
  `REFERENCE MONTAGE / FINAL ART MISSING`; they are not presented as final art.

## Files

- `AI-SERIAL-CP-LEMO-02-STORYBOARD.png` — contact sheet of all 13 plans.
- `frames/SH01.png` … `frames/SH13.png` — individual visual plan boards.
- `KEYFRAMES.md` and `keyframes/` — initial, middle and end keyframes for the
  selected five-second opening fragment.
- `SHOT_LIST.md` — timing, IDs, action, composition, light, sound and
  continuity.
- `PROMPTS.md` — exact prompts for only the missing images; not executed.
- `LEMO_METHOD.md` — findings from the official Lemo-Opuscar source and the
  recommended non-CP01 approach.
- `SOURCES.md` — source paths, reuse decisions and integrity hashes.
- `make_storyboard.py` — reproducible contact-sheet builder.

## Rebuild the boards

```powershell
python .\make_storyboard.py
```

This uses existing local images and Pillow only. It does not call an image
model, paid API, Kaggle or video renderer.
