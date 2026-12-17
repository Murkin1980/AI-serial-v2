# Текущий процесс • 17 декабря 2026
- [Murkin1980/AI-serial-v2 / main](https://github.com/Murkin1980/AI-serial-v2/tree/352f2ce81303f54220692ade1e8e3b42beb5707f) — 352f2ce81303f54220692ade1e8e3b42beb5707f
- [Murkin1980/AI-serial-v2 / codex/pilot-scene-e01-s006](https://github.com/Murkin1980/AI-serial-v2/tree/1157abe5b3ec82ff6c4cd9f3fff8cbd3388b3191) — 1157abe5b3ec82ff6c4cd9f3fff8cbd3388b3191
- [Murkin1980/Murat-AI-serial / codex/blender-animation](https://github.com/Murkin1980/Murat-AI-serial/tree/63662dd504b0d433def32529f4b7786da06a8558) — 63662dd504b0d433def32529f4b7786da06a8558
- [Murkin1980/murat-project-engineer / codex/character-face-cp-char-01](https://github.com/Murkin1980/murat-project-engineer/tree/ebf5d0c2ac429c9929390690c482d502919840be) — ebf5d0c2ac429c9929390690c482d502919840be

Снимок веток — EXTERNAL-SOURCES-LOCK.json. Удалённый HEAD не описывает незакоммиченные файлы ноутбука. AGENTS.md и docs/governance/SCOPE-CHANGE-CONTROL.md найдены в MPE. В деревьях main и ветки пилота AI-serial-v2 корневого AGENTS.md не найдено. Область изменения ограничена документами аудита, проверками и их результатами в ветке пилота.

![Схема](AS-IS.png)

1. AI_SERIAL_BIBLE.md, characters/ARMAN_SEITOV.md, TEASER_SCENE_SHEETS.md и STORYBOARD_SHOT_TEMPLATE.md формируют контекст. Арман в спальне в Алматы. studio/worker.js обслуживает Studio. Доказательств исполнения всей цепочки внутри Worker нет.
2. В production/pilot-preproduction уже есть PILOT_DIRECTOR_SHOT_LIST, BLENDER_PRODUCTION_JOBS, GEMINI_TASKS_E01_S006 и VIDEO_GENERATION_JOBS. Последний различает простые и сложные планы, оставляет pose неподтверждённым. Gemini представлен заданиями. Рабочая интеграция Runway, тарифы и исполненные запросы не подтверждены.
3. В blender_scene/E01-S006-control-job.json 480 кадров при 16 fps. SH01 1–128, SH02 129–352, SH03 353–480. build_e01_s006_control.py опирается на motion_library и экспорт поз. В results есть несколько копий. Для проверки взят E01-S006-control-frames-v2, без объявления его утверждённым мастером.
4. Лично сверены Git blob ID RGB/Depth/Normal кадра 240, заголовки PNG и двух EXR 832×480, pose_000240.json (sit_down, phase 0.5) и control_maps.json. Голубые блоки занимают центр, лицо оценить невозможно. Каталоги содержат выборку 64/240/416. Плотной последовательности в этой папке нет. Численные значения глубины не проверены. ENV-04 master/reverse pending по заданию и отчёту.
5. Director использует job.schema.json и handoff.schema.json со строгими полями, assemble_video.py, отдельные тесты. В Murat-AI-serial есть другой черновой run.py с FFmpeg/ffprobe и test_resume.py. Это два места хранения, общий запуск не установлен. 
6. SIKOSH_KAGGLE_HANDOFF.md указывает PROPOSED_NOT_VALIDATED. CP6 и E01-S006-KAGGLE-HANDOFF не удостоверяют загрузку. Отдельно в Library проверены семь MP4 v2 Wan T2V. Профиль B остановился на 17/20. V3 Interim без результата. См. KAGGLE-EVIDENCE.md.

## Состояние лица
01.4 — complete_character_rig_probe.py ставит тестовые ключи. 01.5 — build_expression_library.py, happy по 0.8 с обеих сторон. 01.6 — Visemes 01/02, отчёт BLOCKED_PENDING_AUDIO_AND_TOOL. 01.7–8 — build_arman_candidates.py, просмотрены три прокси A/B/C. 01.9 — build_animation_demo.py, проверен доступный MP4. 01.10 — заявленный PASS_WITH_DECLARED_LIMITS и 31 тест не воспроизводились. На HEAD также есть 01.11, кандидат без художественного утверждения. Анализ CP-ANIM-RESEARCH-01.zip сопоставлен с кодом, не принят автоматически.
