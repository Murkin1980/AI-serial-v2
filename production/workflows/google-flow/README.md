# Google Flow — AI Serial Production Guide

**Status:** PROPOSED / PILOT (not a canon change)  
**Date:** 2026-11-13  
**Owner project:** `Murkin1980/AI-serial-v2`  
**MPE decision:** `EXTEND_EXISTING`  
**Scope:** visual assets → Flow characters → shot-level video experiments → review → approved production assets.

## 0. Source of truth and non-negotiables

Flow is a **generation tool, not the series bible**. No Flow-generated appearance, voice, gesture, event, costume, period detail, or dialogue becomes canon without explicit owner approval.

Read before preparing a shot:
1. `AI_SERIAL_BIBLE.md` and the owner-approved episode screenplay;
2. `SEASON_01_CONCEPT.md` and `BRANCH_TREE.md`;
3. the relevant character dossiers under `characters/`;
4. production-side character profiles under `production/characters/<slug>/CHARACTER.md`;
5. `production/PRODUCTION_FRAMEWORK.md`, scene map, shot list and storyboard.

**Conflict rule:** follow the approved current script and the source-of-truth hierarchy. `characters/SEASON_01_CHARACTER_ROSTER.md` currently contains older episode labels; do not infer episode canon from its historical labels alone. `BRAINSTORM_ARCHIVE.md` is never automatic canon.

**MPE scope:** reuse approved character sheets, existing shot assets, continuity/review gates, and established GitHub structure. No new repository, autonomous sync, API automation, pipeline replacement, or deep architecture change for the pilot.

## 1. Project setup in Flow

Open [Google Flow](https://flow.google.com/) in the existing Google account with the user's Google AI Pro subscription. Name the pilot project `AI_SERIAL_S01_PILOT`. If a suitable existing Flow project already contains correct pilot assets, reuse it rather than duplicating.

Inside that project:
- Use **Characters** for recurring approved people.
- Use **Uploads / Images** for approved master assets.
- Use **Collections** to organize by `CHARACTERS`, `LOCATIONS_2000`, `PROPS_2000`, `E01_SHOTS`, `APPROVED_TAKES` when available.
- Search project assets by name or use `@` references.
- Use `Scenebuilder` only for clip sequencing and provisional editorial tests; the final editing master should be exported and archived.
- Disable sound during motion-only identity tests when the UI offers a silent-output setting, to avoid confusing a generated voice with approved dialogue.

**GitHub cannot be attached as a live source-of-truth branch inside standard Flow UI.** Download or otherwise stage the approved visual assets and upload them to Flow manually. Keep an asset ID and source Git path in the shot record. Do not assume two-way sync.

## 2. Character ingestion protocol (critical)

For each character:
1. Verify the dossier, `APPROVED VISUAL MASTER` status, and exact master asset path in GitHub. Confirm the actual binary exists before preparing an upload.
2. Prepare **1–2 clean approved images**: best face/three-quarter identity view and a compatible full-body/costume view. If using a multi-view character sheet, crop separate references without changing design. Retain the full sheet in GitHub.
3. On desktop Flow, open project → **Characters** → **New Character**.
4. Describe only approved identity anchors, wardrobe and stable visual style. Add the 1–2 approved images; name the entry with a unique stable identifier, e.g. `S01_YURI_PAK`.
5. Voice: select or create only after an approved voice/language test. If voice is not approved, do not treat any generated voice as canon.
6. Save. Then create a short identity check: neutral motion, face visible, matching costume and era. Record PASS/FAIL before use in plot shots.
7. In later prompts call saved characters with `@S01_YURI_PAK` (select actual suggested project asset; typing a label alone is not proof that the reference resolved).

**Important:** Google claims improved character consistency, but every generated take still requires human identity inspection. Characters are not a replacement for frame-level and costume-state locks.

### Approved anchor examples verified in the repository

**Юрий Пак**  
Canonical profile: `production/characters/yuri_pak/CHARACTER.md`  
Reserved master: `production/characters/yuri_pak/YURI_PAK_MASTER_CHARACTER_SHEET.jpg`  
Age 33 in pilot; Korean Kazakh / Koryo-saram; dark brown eyes; short black side-parted hair; elongated moderately narrow face; straight dark brows; clean-shaven; restrained, slightly skeptical expression. Gray-olive practical jacket; gray sweater over shirt; dark trousers and dark shoes. Visual style: cinematic 2D/3D hybrid, graphic-novel realism, restrained ink contours, subtle halftone, painterly materials, period-accurate early-2000s clothing. No K-pop / K-drama glamor treatment.

**Нежат**  
Canonical profile: `production/characters/nezhat/CHARACTER.md`  
Reserved master: `production/characters/nezhat/NEZHAT_MASTER_CHARACTER_SHEET.jpg`  
Age 40 in pilot; Uyghur Kazakh journalist; short dark hair with moderately receding hairline; dark brown eyes; oval-elongated face; brown practical jacket, blue shirt, dark pants, shoulder bag. **Scar lock:** small, old, fully healed scar on anatomical RIGHT side of forehead; never mirror, move, redden or enlarge it. Visual style matches approved hybrid animation. Future character arc is a WORKING DRAFT, not canon.

For all other characters (Arman, Marat, Aschat, Leila, Alina, etc.), load their individual GitHub production profiles before filling in identity descriptions. Never fill gaps from memory or invent visual traits.

## 3. Upload matrix: what belongs in Flow

| Input | Source | Upload to Flow | How used |
|---|---|---|---|
| Approved master character sheet | `production/characters/<slug>/` | Yes: clean face + full body crop | Create saved Character |
| Additional approved face angles | Same character folder | Only as needed | Identity/shot references |
| Costume state | Approved costume reference for scene/era | Yes when costume differs | Ingredient or frame |
| Approved scene storyboard | Episode storyboard | Yes | Start frame / end frame |
| Environment/location reference | Approved production asset | Yes, without unrelated people | Ingredient |
| Prop/vehicle reference | Approved production asset | Yes, isolated | Ingredient |
| Script/scene text | Canonical repo files | **No assumption of automatic reading** | Transform manually into shot prompt and shot manifest |
| Historic details / branch rules | Bible, scene sheet | Not as an image library by default | Hard constraints in prompt and review |
| Generated draft clip | Flow project | Retain until review | Take, not canon |
| Approved clip | Exported from Flow | Archive externally with versioned manifest | Edit/production delivery |

Do not upload an entire GitHub repository or large, contradictory batches of reference sheets and expect Flow to infer authority.

## 4. Shot workflow

```text
Approved script + Bible + dossier
  → Scene map / shot list / storyboard
  → Asset / consistency gate
  → Select Flow mode and reference set
  → Generate smallest test take
  → Review identity / continuity / action / era / camera
  → Fix one variable, regenerate if necessary
  → Owner approves take
  → Export file and record metadata
  → Editorial assembly
```

Use **Characters** when character consistency matters; **Ingredients** for a person/object/location reference composition; **Frames** when the shot has an approved beginning/end composition; **image animation** for one approved still; **video editing / extension** only for well-defined fixes or continuation. Supported options change by model and country; inspect current Flow UI.

Use Blender previs from the existing production framework for complex blocking, multi-character geometry, moving vehicles and camera paths. Do not force all shots through Blender.

## 5. Canonical prompt template

```text
PROJECT: AI SERIAL S01
EPISODE / SCENE / SHOT: [S01E01_SCxx_SHxxx]
INPUT CHARACTER: @[saved Flow character, selected in UI]
VISUAL SOURCE: [approved GitHub file path]
STYLE: cinematic 2D/3D hybrid animation, graphic-novel realism,
restrained ink outlines, subtle halftone, painterly fabric and skin,
natural realistic anatomy and proportions. Not live action.
PLACE / YEAR: [Kazakhstan, city, exact story year]
ACTION: [one small concrete action, timing, pauses]
CAMERA: [framing, lens feel, static / exact movement]
LIGHT: [consistent with adjacent shots]
COSTUME / PROPS: [approved states only]
CONTINUITY: [identity anchors, scar/hand/wardrobe/prop positions]
PERIOD LOCK: no future vehicles, smartphones, modern flat screens,
modern architecture or props unavailable in that year unless
approved by the alternative-history branch.
NEGATIVE: do not change face, hairstyle, ethnicity, clothing,
character age, animation style, frame geography, or intended action.
OUTPUT INTENT: short draft take for shot review, not final canon.
```

Reference the *actual uploaded assets* in the Flow editor; a text mention of a local GitHub path is only provenance, not a connected source.

## 6. Two bounded pilot experiments

### Pilot A — Юрий Пак, identity and motion

Goal: see whether the same saved character survives 2–3 short shots.

Upload only his approved character references. Create Flow character `S01_YURI_PAK`. Test three minimal shots with the exact same costume and visual style: (1) three-quarter neutral shot, blink; (2) glance down at a paper and look up; (3) restrained skeptical reaction, static camera. Keep set, light and age fixed across all three. No new plot material or dialogue.

PASS if face, head/hair proportions and costume remain recognizably identical in every take with no frame-level face drift and no accidental photorealistic conversion. If FAIL, adjust reference selection or shorten action, not the character's identity.

### Pilot B — Нежат, identity-marker stress test

Use approved master; saved `S01_NEZHAT`; small right-forehead scar. Test (1) neutral forward view; (2) modest 3/4 turn; (3) looking down at printed paper then up. Inspect anatomical RIGHT versus mirrored shot. Preserve brown jacket/blue shirt and hybrid animation style.

PASS only when scar remains correctly situated, healed, subtle and unmirrored, with stable identity. Otherwise reject the take.

**Minimal business value experiment:** evaluate whether approved master → reusable Flow Character → 3 reviewable short clips reduces repeated prompting and identity drift versus ad hoc image-to-video, with no requirement for custom integration. Record attempts, credits used, PASS/FAIL and operator time manually. Expand only if experiment passes.

## 7. Shot manifest / review record

Save a sidecar record alongside approved exports, with these fields:

```yaml
shot_id: S01E01_SCxx_SHxxx
status: DRAFT_TAKE # DRAFT_TAKE | REVIEWED | APPROVED | REJECTED
story_year: 2000
source_script: episodes/01_SEVEN_MINUTES/...
character_ids:
  - S01_YURI_PAK
source_asset_paths:
  - production/characters/yuri_pak/YURI_PAK_MASTER_CHARACTER_SHEET.jpg
flow_project: AI_SERIAL_S01_PILOT
flow_asset_names: []
flow_model: ""
generation_mode: Characters+Ingredients
prompt_version: v001
take_version: t001
credits_spent: null
identity_pass: false
costume_pass: false
period_pass: false
camera_action_pass: false
style_pass: false
owner_approved: false
export_path: ""
notes: ""
```

Archive original approved exports in the project's established production storage convention. Avoid committing large videos directly to Git without an explicit LFS/storage policy.

## 8. Android quick start

1. Open the Google Flow Android app; choose the existing `AI_SERIAL_S01_PILOT` project.
2. Use **Add → Upload → Media** to select an approved character image already downloaded onto the phone.
3. To reference a saved project character or asset, type `@` and select it from suggestions.
4. Choose **Video**, orientation, model, length and number of outputs. For a still use **Animate**.
5. Produce a short draft, inspect face/costume/era/style, retain only reviewable takes.

The desktop interface is preferable for initial Character library setup, organizing Collections and Scenebuilder; current functionality may vary by platform. Use Android for lightweight generation/review after character ingestion.

## 9. Prompts for copy/paste

**Юрий motion test:**

```text
@S01_YURI_PAK. AI Serial cinematic 2D/3D hybrid animated
graphic-novel realism, restrained ink contours, subtle halftone,
painterly skin and clothing, natural proportions. A Kazakh-Korean
journalist, 33, wearing his approved gray-olive jacket and gray sweater,
in a period-accurate Kazakhstan newsroom in year 2000. Medium close-up,
locked camera. He looks down at a printed document, blinks, then
raises his eyes with a restrained skeptical expression. Subtle natural
motion, no dialogue. Preserve the exact identity and outfit from the
uploaded character reference. No live-action photorealism, no K-pop
styling, no smartphones, no LCD monitors, no modern office technology.
```

**Нежат scar test:**

```text
@S01_NEZHAT. AI Serial cinematic 2D/3D hybrid animated
graphic-novel realism, restrained ink contours, subtle halftone,
painterly skin and fabrics. Kazakhstan regional journalist, 40,
wearing the approved brown jacket and blue shirt. Medium close-up,
stationary camera, period-accurate office in year 2000. He carefully
turns from front view to a gentle three-quarter view, then looks down
at a paper. Preserve exact approved facial identity. Keep the small old
fully healed scar on his anatomical RIGHT forehead; do not flip sides,
enlarge or redden it. No modern gadgets, no photorealistic live action.
```

**Both prompts are tests**, not authorized dialogue or new screenplay scenes.

## 10. Gates and constraints

- Pre-generation: owner-approved master, correct source paths and file existence, approved visual style, exact era, costume, props, storyboard.
- Post-generation: identity/face; scar and other unique landmarks; silhouette; costume; background continuity; camera/action accuracy; period accuracy; consistent animation style; unintended changes; voice only if separately approved.
- A first take is always a DRAFT, never a MASTER.
- Avoid generating historical public figures as unmarked factual footage; maintain clear fictional/alternative-history presentation.
- External sharing links can expose generated assets; do not publish confidential production references casually.
- No automatic upload/download sync to GitHub is implied by the current Flow product.
- Do not spend the full Pro credit budget on exploratory takes before the two pilot gates pass.

## 11. References (verified 2026-11-13)

- [Google Flow — Create videos (desktop)](https://support.google.com/flow/answer/16353334?co=GENIE.Platform%3DDesktop&hl=en-0)
- [Google Flow — Create videos (Android)](https://support.google.com/flow/answer/16353334?co=GENIE.Platform%3DAndroid&hl=en-0)
- [Google Flow — Manage projects and Characters](https://support.google.com/flow/answer/16935308?co=GENIE.Platform%3DDesktop&hl=en-4)
- [Google Flow — Edit videos and Scenebuilder](https://support.google.com/flow/answer/16935718?co=GENIE.Platform%3DDesktop&hl=en)
- [Google Flow official site](https://flow.google.com/)

## 12. Pending owner decisions (no deep-change)

- Confirm which current approved character master binaries are present and available for actual Flow upload.
- Confirm visual comparison scores and whether to adopt Flow for pilot shots after the two controlled tests.
- Approve any permanent character voice, if needed; not part of this initial documentation PR.

**This documentation does not modify the script, canon, roster, production architecture or release process.**
