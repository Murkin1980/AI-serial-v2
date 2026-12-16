# PILOT CANON AUDIT — «СЕМЬ МИНУТ» (E01)

**Checkpoint:** CP-D01 — Canon recovery  
**Executor:** Arena  
**Date:** 2026-12-16  
**Repository:** `Murkin1980/AI-serial-v2`  
**Branch:** `arena/0e41102b-ai-serial-v2` (active, branched from `main` @ `352f2ce`)  
**Decision:** EXTEND_EXISTING  
**Budget:** $0 (no paid APIs, no GPU, no deployment)

---

## 1. Sources read

| # | Source | Role | Status |
|---|---|---|---|
| 1 | `README.md` | Project orientation | Read |
| 2 | `AGENTS.md` | Agent rules | **ABSENT** — no `AGENTS.md` in this repository (see §6) |
| 3 | `AI_SERIAL_BIBLE.md` | Series Bible — source of truth | Read |
| 4 | `SEASON_01_CONCEPT.md` | Season 01 structure | Read |
| 5 | `BRANCH_TREE.md` | Canonical branch tree | Read |
| 6 | `V2_MIGRATION_NOTE.md` | V1→V2 migration rule | Read |
| 7 | `BRAINSTORM_ARCHIVE.md` | Historical archive (not canon) | Read |
| 8 | `episodes/01_SEVEN_MINUTES/SCENE_MAP.md` | Pilot scene skeleton (45 scenes) | Read |
| 9 | `episodes/01_SEVEN_MINUTES/TEASER_SCENE_SHEETS.md` | Detailed sheets E01-S001–S006 | Read |
| 10 | `episodes/02_TECHNOCRATS.md` | Series 2 concept | Read (context) |
| 11 | `episodes/03_LAWYERS.md` + `SCREENPLAY_DRAFT_V1.md` | Series 3 (script draft) | Read (context) |
| 12 | `characters/*.md` (16 dossiers + roster + templates) | Character canon | Read |
| 13 | `production/PRODUCTION_FRAMEWORK.md` | Production hierarchy & rules | Read |
| 14 | `production/VISUAL_STYLE_BIBLE.md` | Visual language (§14 hierarchy) | Read |
| 15 | `production/SCENE_TEMPLATE.md`, `STORYBOARD_SHOT_TEMPLATE.md` | Templates | Read |
| 16 | `production/E01_ASSET_MANIFEST.md` | Asset registry | Read |
| 17 | `production/workflows/comfyui/README.md` | ComfyUI routing contract | Read |
| 18 | `production/characters/<slug>/` (16 folders) | Approved visual masters + CHARACTER.md | Verified |
| 19 | `studio/README.md`, `studio/DEPLOYMENT.md`, `studio/index.html`, `studio/worker.js`, `wrangler.json` | Studio contracts | Read |
| 20 | `memory_graph/` (entities/relations/README/SCHEMA/UPDATE_WORKFLOW) | Memory index | Read |
| 21 | `development/SCRIPT_DEVELOPMENT_WORKFLOW.md` + `WORKING_DRAFTS/` | Canon staging workflow | Read |

---

## 2. Recovered canon

### 2.1 Pilot scenario — «Семь минут» (E01)

**Status:** CANON (approved pilot).  
**Format:** 40–45 min, alternative history / political thriller / chaos theory.  
**Core premise:** a 7-minute document-delivery delay starts a chain of small decisions that produces a new history. Nobody alone creates the new history; many small decisions make it inevitable.

**Canonical causal chain (from `AI_SERIAL_BIBLE.md` §2):**

1. small traffic accident creates a jam;
2. presidential aide is late;
3. address is handed via state television;
4. envelope lands on the wrong desk;
5. young producer opens it early;
6. he calls journalist Arman Seitov;
7. Arman publishes an unconfirmed note about a possible power transition;
8. officials start reacting to the publication and to each other;
9. a self-fulfilling rumor of a succession struggle appears;
10. regional akim Marat Bekenov first thinks about presidency;
11. external analytical systems begin to record a crisis that does not yet exist;
12. after the president's official statement, reactions already follow the morning-launched trajectory;
13. a random debate error sharply strengthens Bekenov;
14. another file-transfer error causes protest mobilization;
15. an ambiguous police order, fear and a random shot reach the point of no return.

**Final visual symbol:** a toy butterfly that fell on the car floor and distracted the driver before the first accident.  
**Final titles:** «ЭТОГО НЕ БЫЛО.» / «НО ДОСТАТОЧНО БЫЛО СЕМИ МИНУТ.»

**Structure (canon, from Bible §8):** TEASER → ACT 1 (first fluctuation) → ACT 2 (self-fulfilling rumor) → ACT 3 (official decision) → ACT 4 (branching) → ACT 5 (small error) → ACT 6 (point of no return) → FINAL / CAUSAL REVEAL.

**Production scene skeleton:** 45 scenes, `E01-S001` … `E01-S045` (`episodes/01_SEVEN_MINUTES/SCENE_MAP.md`). Scenes S001–S006 have detailed approved scene sheets (`TEASER_SCENE_SHEETS.md`).

### 2.2 Characters

| Character | Type | Status | Visual master | Source |
|---|---|---|---|---|
| Арман Сейтов (Arman Seitov), 29, journalist | CORE | CANON | APPROVED (2026-10-28) | `characters/ARMAN_SEITOV.md`, `production/characters/arman_seitov/` |
| Мать Армана (Mother of Arman) | FAMILY | CANON (via phone in E01) | required if shown physically — **MISSING** | `characters/MOTHER_OF_ARMAN.md` |
| Марат Бекенов (Marat Bekenov), 46, regional akim | EPISODE_POLITICAL | CANON | APPROVED (2026-10-28) | `characters/MARAT_BEKENOV.md` |
| Ермек Сарсенов (Ermek Sarsenov), 63, old apparatchik | RECURRING / FUNCTIONAL | CANON | APPROVED (2026-10-28) | `characters/ERMEK_SARSENOV.md` |
| Данияр Нуртаев (Daniyar Nurtayev), 26, young TV producer | FUNCTIONAL / PILOT KEY SUPPORTING | CANON | APPROVED (2026-10-28) | `characters/DANIYAR_NURTAEV.md` |
| Асхат Тлеубаев (Ashat Tleubaev) — presidential aide | FUNCTIONAL / KEY SUPPORTING | CANON (role); BIO working draft | APPROVED visual master; hard anchors: rectangular glasses + mole on right cheek | `production/characters/askhat_tleubaev/`, `development/WORKING_DRAFTS/E01_SECONDARY_CAST/presidential_aide.md` |
| Виктор Ковалёв (Viktor Kovalev) — government driver | FUNCTIONAL / KEY SUPPORTING | CANON (role); BIO working draft | APPROVED visual master | `production/characters/viktor_kovalev/` |
| Юрий Пак (Yuri Pak) — Arman's colleague | FUNCTIONAL | APPROVED visual master | APPROVED | `production/characters/yuri_pak/` |
| Алина Ибраева (Alina Ibraeva) — Lada driver's daughter | EPISODE_HUMAN | APPROVED visual master; butterfly tracked as prop | APPROVED | `production/characters/alina_ibraeva/` |
| Руслан Ибраев (Ruslan Ibraev) — white Lada driver, father | EPISODE_HUMAN | APPROVED visual master | APPROVED | `production/characters/ruslan_ibraev/` |
| Нурлан Ахметов (Nurlan Akhmetov) — young police captain | FUNCTIONAL / KEY SUPPORTING | APPROVED visual master; winter uniform ref approved | APPROVED | `production/characters/nurlan_akhmetov/` |
| Лейла Магомедова (Leila Magomedova) — CEC sysadmin | FUNCTIONAL | APPROVED visual master | APPROVED | `production/characters/leila_magomedova/` |
| Нежат (Nezhat) — regional journalist | FUNCTIONAL | APPROVED visual master | APPROVED | `production/characters/nezhat/` |
| Союзник Бекенова (Bekenov ally) | FUNCTIONAL | REVIEW | APPROVED visual master | `production/characters/bekenov_ally/` |
| Старший редактор ТВ (TV senior editor) | FUNCTIONAL | REVIEW | APPROVED visual master | `production/characters/tv_senior_editor/` |
| Уборщица (TV cleaner) | FUNCTIONAL | placeholder-level | master sheet exists; no CHARACTER.md | `production/characters/tv_cleaner/` |
| Ассистент дебатов (Debate assistant) | FUNCTIONAL | placeholder-level | master sheet exists; no CHARACTER.md | `production/characters/debate_assistant/` |

**Rule:** no new permanent character details without explicit owner approval. Biography of supporting characters remains WORKING DRAFT until promoted.

### 2.3 Character sheets / visual masters

- 16 production character folders under `production/characters/`.
- 14 approved master character sheets committed as images (12 synced into `studio/assets/`, 2 with `localImage: null` in the Studio snapshot: `bekenov_ally`, `tv_senior_editor`).
- Each approved folder contains `README.md` + `CHARACTER.md` + master sheet (per `PRODUCTION_FRAMEWORK.md` Character Folder Contract).
- **Gap:** `tv_cleaner` and `debate_assistant` folders have a master sheet and README but **no `CHARACTER.md`** — flagged NEEDS_REVIEW in the asset registry (CP-D04).

### 2.4 Visual style

- **Approved visual language:** cinematic 2D/3D hybrid, graphic-novel realism, restrained ink contour, subtle halftone texture, realistic anatomy, no superhero aesthetics (per character sheets).
- **Visual hierarchy rule (`VISUAL_STYLE_BIBLE.md` §14):** environment → watercolor / painterly; primary moving subject → 3D / volumetric. Purpose: attention hierarchy, not a 2D-vs-3D demonstration. To be verified on the teaser before promoting to full canon.
- **Period gate:** early-2000s Kazakhstan (Astana/Almaty). CRT monitors, wired phones, early mobiles, period vehicles, no modern smartphones/LED/AirPods unless separately justified.

### 2.5 Locations / environments

19 environment masters defined in `production/E01_ASSET_MANIFEST.md` (ENV-01 … ENV-19): government complex, Astana road/intersection/old bridge, state TV newsroom, Arman home/bedroom, Arman newsroom, ministry offices, Bekenov office/HQ, Moscow office, Washington office, broadcast studio, public montage set, bank, campaign montage, debate studio, polling station, election-night newsroom, CEC interior, CEC square/protest space, Almaty dawn reflection.

**Gap:** only descriptions exist — no environment master images committed yet. All ENV refs are NEEDS_REVIEW/MISSING for visual development (CP-D04).

### 2.6 Dialogues

Canonical dialogue preserved in scene sheets and scene map:

- E01-S001: «Через старый мост.» / «Там пробка.»
- E01-S005: «Ты только никому.» / «Он уходит.»
- E01-S006: «Что?» / «Он уходит.» / «Кто?» / «Президент.»
- E01-S008: «А если неправда?»
- E01-S010: «Они уже знают.»
- E01-S013: «Тебя нет в списке.» / «В каком списке?»
- E01-S016: «Я принял решение не участвовать в следующих президентских выборах.»
- E01-S017: «Ты написал это четыре часа назад.» / «Я не знал.» / «Теперь никто не поверит.»
- E01-S023: «Почему вы решили участвовать?» / «Потому что страна нуждается в выборе.»
- E01-S025: «Есть сотня планов.» / «Тот, чей план случайно переживёт остальные.» / «Никто этого не сделал.»
- E01-S032: «Похоже, всё получилось.» / «Что получилось?»
- E01-S038: «Не допустить беспорядков.»
- E01-S028: «А кому на самом деле достался завод?»

Dialogues must not be rewritten in production breakdown; only shot coverage may add non-dialogue beats.

### 2.7 Storylines

- **A-story:** political branch — Bekenov's accidental candidacy.
- **B-story:** Arman — observes, investigates, publishes, becomes part of the chain.
- **C-story:** family and human cost — Arman's mother; ordinary people (Lada driver family, crowd, police).

### 2.8 Previously approved owner decisions

1. Pilot «Семь минут» is approved canon (Bible, Season Concept, Branch Tree).
2. Series 2 «Технократы» (2006) and Series 3 «Юристы» (2007) are CANON CONCEPT branches from ROOT.
3. Visual masters for Arman, Marat, Daniyar, Ermek approved 2026-10-28; hard identity anchors locked (Arman: dark messenger bag; Marat: dark thin document folder; Ashat: rectangular glasses + mole on right cheek; Nurlan: winter uniform with back-marking correction lock).
4. Production routing: simple shots → direct reference-based generation; complex shots → Blender rough previs → ComfyUI control → video model.
5. Character folder contract: APPROVED = register immediately (README + CHARACTER.md + master path + manifest + memory graph).
6. Studio: EXTEND_EXISTING; dashboard pinned to commit `24b40c2…`; Worker + Cloudflare Access gating; no deployment performed.

---

## 3. Branch and task status

- Current branch: `arena/0e41102b-ai-serial-v2` (active), branched from `main` @ `352f2ce`.
- Working tree clean at start.
- Existing branches: `main`, `arena/0e41102b-ai-serial-v2`. **No** `arena/pilot-director-preproduction` branch existed.
- Per the checkpoint instruction, a dedicated branch `arena/pilot-director-preproduction` was requested if absent. **Decision:** all work continues on the active session branch `arena/0e41102b-ai-serial-v2` (session-bound branch rule); a duplicate branch would split the session and is not created. This is recorded here explicitly.

### Unfinished / open tasks found

| Task | Status | Note |
|---|---|---|
| E03 «Юристы» screenplay | SCRIPT_DRAFT V1 / OWNER REVIEW | Not final canon — does not block pilot preproduction |
| E01–E02 Aidar ↔ Bekenov link | WORKING DRAFT | Not canon |
| E01 secondary cast bibles | WORKING DRAFT | Roles canon, biographies working |
| Pilot ensemble seeding | WORKING DRAFT | Not canon |
| Scene sheets S007–S045 | NOT STARTED | Only S001–S006 have detailed sheets |
| Shot lists / storyboards | NOT STARTED | Production Framework requires approved scene map first — scene map exists |
| Environment master images | MISSING | Descriptions only |
| `tv_cleaner`, `debate_assistant` CHARACTER.md | MISSING | Folder contract incomplete |
| Mother of Arman visual master | MISSING | Required only if shown physically |
| Studio deployment | PENDING (Google IdP setup) | Not part of this checkpoint; no deployment performed |

**No blocker for CP-D02…CP-D08.** The approved pilot script + scene map + teaser sheets + asset manifest constitute a sufficient production source.

---

## 4. Canon integrity checks (CP-D01)

- ✅ Scenario, characters, visual masters, locations, dialogues recovered from existing approved documents — nothing re-invented.
- ✅ No new characters or events invented in this audit.
- ✅ Scene IDs and dialogue taken verbatim from `SCENE_MAP.md` / `TEASER_SCENE_SHEETS.md`.
- ✅ Working drafts kept at WORKING_DRAFT status; not promoted to canon.
- ✅ `BRAINSTORM_ARCHIVE.md` treated as reference only.

## 5. Deviations / notes

- `AGENTS.md` is referenced by the task but **does not exist** in this repository. The repository's operative agent/production rules live in `README.md`, `development/SCRIPT_DEVELOPMENT_WORKFLOW.md`, `production/PRODUCTION_FRAMEWORK.md` and `AI_SERIAL_BIBLE.md` §11. These were used as the governing rules.
- Blender Director skill lives in a **separate repository** (`Murkin1980/murat-project-engineer`), not in this repo — reviewed remotely for CP-D05 (see `CODEX_HANDOFF.md`).

## 6. Blockers

**None.** Canon is complete and sufficient for pilot preproduction. The only open items are production-side gaps (environment images, two character dossiers, mother visual master) that are tracked in `PRODUCTION_ASSET_REGISTRY.json` and do not stop the director shot list or first production scene.

**Next checkpoint:** CP-D02 — script breakdown.
