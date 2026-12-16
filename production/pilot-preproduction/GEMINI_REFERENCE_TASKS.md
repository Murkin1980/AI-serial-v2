# GEMINI REFERENCE TASKS — Pilot «Семь минут» (E01)

**Checkpoint:** CP-D04 — Production asset registry → reference generation tasks  
**Executor:** Arena  
**Date:** 2026-12-16  
**Source:** `PRODUCTION_ASSET_REGISTRY.json` (statuses EXISTS / APPROVED / NEEDS_REVIEW / MISSING)

## Rules

- Generate **only** the references marked below as `GEMINI_TASK`. Do not generate anything already `EXISTS`/`APPROVED`.
- No new images without necessity — this list is the necessity list.
- All references must respect the approved visual language: **cinematic 2D/3D hybrid, graphic-novel realism, restrained ink contour, subtle halftone texture, realistic anatomy, no superhero aesthetics**.
- Period accuracy gate: early-2000s Kazakhstan (Astana/Almaty). CRT monitors, wired phones, early mobiles, period vehicles. No modern smartphones, flat LED displays, AirPods, modern UI patterns.
- Character identity: use the approved `FACE MASTER` / `BODY MASTER` / `BACK MASTER` from the production character folder. Never redesign approved recurring characters, environments, vehicles or hero props.
- For each generated reference: record source prompt, model, generation ID, seed if exposed, output path, and review verdict in the shot/asset manifest.

## Priority 1 — First production scene (CP-D06) dependencies

These are required before the first production scene (`E01-S006`, Arman wakes) can be generated:

| # | Task ID | Type | Description | Status |
|---|---|---|---|---|
| 1 | `GEMINI_TASK.ENV-04.bedroom.master` | Environment master | Almaty modest apartment bedroom, morning state, bedside phone/clock, cold natural morning light; watercolor/painterly environment | MISSING |
| 2 | `GEMINI_TASK.ENV-04.bedroom.reverse` | Environment reference | Bedroom reverse angle / left-right wall refs | MISSING |
| 3 | `GEMINI_TASK.char.arman_mother.master` | Character master (if shown physically) | Mother of Arman — only required if the scene shows her physically; currently E01-S032 is phone-only, so this stays MISSING until owner approves showing her | MISSING |

## Priority 2 — Teaser chain (E01-S001 → E01-S006) dependencies

| # | Task ID | Type | Description | Status |
|---|---|---|---|---|
| 4 | `GEMINI_TASK.ENV-01.gov_complex.master` | Environment master | Astana government complex exterior, winter early morning, driveway/checkpoint/curb, period street lighting, blue-hour and cold daylight variants | MISSING |
| 5 | `GEMINI_TASK.ENV-01.gov_complex.reverse` | Environment reference | Reverse angle + wall refs | MISSING |
| 6 | `GEMINI_TASK.ENV-02.road_intersection.master` | Environment master | Astana intersection on old-bridge route, winter road surface, safe accident blocking map | MISSING |
| 7 | `GEMINI_TASK.ENV-03.newsroom.master` | Environment master | State TV newsroom wide; CRT monitors, wired phones, early-2000s furniture | MISSING |
| 8 | `GEMINI_TASK.ENV-03.newsroom.young_producer_desk` | Environment reference | Young producer desk cluster (E01-S005) | MISSING |
| 9 | `GEMINI_TASK.ENV-03.newsroom.cleaner_zone` | Environment reference | Editorial desk zone for cleaner scene (E01-S004) | MISSING |
| 10 | `GEMINI_TASK.VEH-01.mercedes.master` | Vehicle master | Government black Mercedes — front/rear/side/3/4 + interior front seats + dashboard period accuracy | MISSING |
| 11 | `GEMINI_TASK.VEH-02.lada.master` | Vehicle master | White Lada — exterior, driver seat, rear/child seating, floor area for butterfly toy, accident continuity state | MISSING |
| 12 | `GEMINI_TASK.VEH-03/04.counterparts` | Vehicle reference | Period-correct generic accident counterpart vehicles (fixed models) | MISSING |
| 13 | `GEMINI_TASK.PROP-002.envelope` | Prop reference | Sealed envelope «ОТКРЫТЬ В 11:45» — macro, flat, position states | MISSING |
| 14 | `GEMINI_TASK.PROP-001.document_folder` | Prop reference | Presidential document folder — macro states | MISSING |
| 15 | `GEMINI_TASK.PROP-003.watch` | Prop reference | Aide wristwatch — macro, time states | MISSING |
| 16 | `GEMINI_TASK.PROP-016.butterfly_toy` | Prop reference | Toy butterfly — final symbol, highest continuity priority; macro and on-floor states | MISSING |

## Priority 3 — Remaining pilot environments

| # | Task ID | Type | Description | Status |
|---|---|---|---|---|
| 17 | `GEMINI_TASK.ENV-05.arman_newsroom.master` | Environment master | Arman newsroom/editorial office — wide, Arman desk, colleague desk, editor zone, CRT setup, day/noon/night variants | MISSING |
| 18 | `GEMINI_TASK.ENV-06.ministry.master` | Environment master | Ministry/government office family (aide office, minister office, meeting rooms, corridor, finance office) | MISSING |
| 19 | `GEMINI_TASK.ENV-07.bekenov_office.master` | Environment master | Bekenov office/early campaign HQ — modest rented room, vertical blinds, fluorescent light, cramped tired atmosphere | MISSING |
| 20 | `GEMINI_TASK.ENV-08.moscow_office.master` | Environment master | Moscow analytical office — compact reusable | MISSING |
| 21 | `GEMINI_TASK.ENV-09.washington_office.master` | Environment master | Washington analytical office — compact, differentiated dressing | MISSING |
| 22 | `GEMINI_TASK.ENV-10.broadcast_studio.master` | Environment master | Official broadcast studio — presidential address setup, period-correct broadcast equipment, no modern LED wall | MISSING |
| 23 | `GEMINI_TASK.ENV-11.public_montage.master` | Environment master | Public montage micro-environments: market, university corridor, ministry corridor, bank floor, embassy corridor, newsroom reaction corner | MISSING |
| 24 | `GEMINI_TASK.ENV-12.bank.master` | Environment master | Bank interior — teller/staff zone, exchange-rate board, CRT terminals, queues | MISSING |
| 25 | `GEMINI_TASK.ENV-13.campaign_montage.master` | Environment master | Campaign montage family — Bekenov HQ, system candidate HQ, reform candidate HQ | MISSING |
| 26 | `GEMINI_TASK.ENV-14.debate_studio.master` | Environment master | Debate TV studio + backstage — corridor, prep tables, stage, moderator position, podiums, audience zone | MISSING |
| 27 | `GEMINI_TASK.ENV-15.polling_station.master` | Environment master | Polling station — entrance, ballot tables, booths, observer table, queue | MISSING |
| 28 | `GEMINI_TASK.ENV-16.election_night.master` | Environment master | Election-night newsroom/HQ — reuse Arman newsroom + Bekenov HQ with night lighting | MISSING |
| 29 | `GEMINI_TASK.ENV-17.cec_interior.master` | Environment master | CEC interior — sysadmin workstation, server/IT corner, operations room, corridor | MISSING |
| 30 | `GEMINI_TASK.ENV-18.cec_square.master` | Environment master | CEC square/protest space — spatial master/map: facade, square, street approaches, police line positions, barriers/lamps/curbs, crowd growth states 30/200/1000, night 02:46–04:03 continuity | MISSING |
| 31 | `GEMINI_TASK.ENV-19.almaty_dawn.master` | Environment master | Almaty dawn reflection scene (E01-S042) — determine reused or dedicated setting after scene sheet | MISSING |

## Priority 4 — Character dossier completion (NEEDS_REVIEW)

| # | Task ID | Type | Description | Status |
|---|---|---|---|---|
| 32 | `GEMINI_TASK.char.tv_cleaner.character_md` | Documentation | Write `CHARACTER.md` for `tv_cleaner` (folder contract incomplete) | NEEDS_REVIEW |
| 33 | `GEMINI_TASK.char.debate_assistant.character_md` | Documentation | Write `CHARACTER.md` for `debate_assistant` | NEEDS_REVIEW |
| 34 | `GEMINI_TASK.char.bekenov_ally.review` | Review | Review `bekenov_ally` master + dossier against canon | NEEDS_REVIEW |
| 35 | `GEMINI_TASK.char.tv_senior_editor.review` | Review | Review `tv_senior_editor` master + dossier against canon | NEEDS_REVIEW |

## Priority 5 — Crowd, poses, sound packs

| # | Task ID | Type | Description | Status |
|---|---|---|---|---|
| 36 | `GEMINI_TASK.crowd.state_30` | Crowd pack | First-30-protester crowd identity pool (E01-S036) | MISSING |
| 37 | `GEMINI_TASK.crowd.state_200` | Crowd pack | 200-person crowd state (E01-S037) | MISSING |
| 38 | `GEMINI_TASK.crowd.state_1000` | Crowd pack | ~1000-person crowd state (E01-S037) | MISSING |
| 39 | `GEMINI_TASK.crowd.identity_pools` | Crowd pack | Reusable identity pools so neighboring shots do not reshuffle faces/clothes | MISSING |
| 40 | `GEMINI_TASK.pose.police_line` | Pose reference | Police line poses (E01-S038–S041) | MISSING |
| 41 | `GEMINI_TASK.sound.cec_night` | Sound environment | Night square ambience, crowd murmur, police radio, sirens | MISSING |
| 42 | `GEMINI_TASK.sound.debate_studio` | Sound environment | Debate studio ambience, moderator, audience | MISSING |

## Not to generate now

- Approved character masters (all 16 production character folders) — already APPROVED.
- Approved character sheets in `studio/assets/` — already APPROVED.
- Existing props list (PROP-001…PROP-016) — EXISTS in registry; only macro/state references listed above where needed for macro shots.
- Any modern/anachronistic asset — prohibited by the period gate.

## Acceptance criteria for each generated reference

1. Matches the approved visual language and period gate.
2. Character references use the approved FACE/BODY/BACK masters without redesign.
3. Environment references follow the `Environment variants` rule from `E01_ASSET_MANIFEST.md` §7: clean master wide, reverse angle, left/right wall references, key prop positions, lighting diagram/state, daytime variants, camera-safe continuity notes.
4. Recorded in the shot/asset manifest with prompt, model, generation ID, seed, output path, and review verdict.
5. No new images generated without necessity — this list is the complete necessity list.
