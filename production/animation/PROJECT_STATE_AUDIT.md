# Снимок до публикации • 17.12.2026

Считаны HEAD и полные рекурсивные деревья шести веток AI Serial и связанных веток из 165 имён MPE. В evidence/heads.json сохранены совпадения путей и Git blob SHA. Ветки и ссылки — снимок на момент проверки.

|Репозиторий|Ветка|HEAD|Элементов|
|---|---|---|---:|
|Murkin1980/AI-serial-v2|feature/ai-serial-studio-scaffold|[bbe1b57d938f3b21c3e7602efc9f63a272a10276](https://github.com/Murkin1980/AI-serial-v2/commit/bbe1b57d938f3b21c3e7602efc9f63a272a10276)|71|
|Murkin1980/AI-serial-v2|arena/0e41102b-ai-serial-v2|[e99ce61fa459ee4fec01d87031b657f22bb55c37](https://github.com/Murkin1980/AI-serial-v2/commit/e99ce61fa459ee4fec01d87031b657f22bb55c37)|166|
|Murkin1980/AI-serial-v2|feat/studio-portal-mvp|[9388364e0ae579116481e06eb30a1d0ff42d478a](https://github.com/Murkin1980/AI-serial-v2/commit/9388364e0ae579116481e06eb30a1d0ff42d478a)|135|
|Murkin1980/AI-serial-v2|docs/google-flow-production-guide-20261113|[b4fef1178850acd534cac4d37d4533271feabacb](https://github.com/Murkin1980/AI-serial-v2/commit/b4fef1178850acd534cac4d37d4533271feabacb)|119|
|Murkin1980/AI-serial-v2|main|[352f2ce81303f54220692ade1e8e3b42beb5707f](https://github.com/Murkin1980/AI-serial-v2/commit/352f2ce81303f54220692ade1e8e3b42beb5707f)|152|
|Murkin1980/AI-serial-v2|codex/pilot-scene-e01-s006|[1157abe5b3ec82ff6c4cd9f3fff8cbd3388b3191](https://github.com/Murkin1980/AI-serial-v2/commit/1157abe5b3ec82ff6c4cd9f3fff8cbd3388b3191)|267|
|Murkin1980/murat-project-engineer|main|[3c456b2a97d45237542ec766c12e22e50a2c45ac](https://github.com/Murkin1980/murat-project-engineer/commit/3c456b2a97d45237542ec766c12e22e50a2c45ac)|1108|
|Murkin1980/murat-project-engineer|codex/blender-director-local-validation|[5724f1732fa7d76ac748b38bf82cbdc28c38035e](https://github.com/Murkin1980/murat-project-engineer/commit/5724f1732fa7d76ac748b38bf82cbdc28c38035e)|1167|
|Murkin1980/murat-project-engineer|codex/blender-director-motion-library|[442716a8343a9811f4bb20feaf9b28180200fe9c](https://github.com/Murkin1980/murat-project-engineer/commit/442716a8343a9811f4bb20feaf9b28180200fe9c)|1182|
|Murkin1980/murat-project-engineer|codex/character-face-cp-char-01|[ebf5d0c2ac429c9929390690c482d502919840be](https://github.com/Murkin1980/murat-project-engineer/commit/ebf5d0c2ac429c9929390690c482d502919840be)|1225|
|Murkin1980/murat-project-engineer|exp-24-ai-serial-trailer|[95f7eb45b052c8efff9c13cb3e1aaed9b73afcd3](https://github.com/Murkin1980/murat-project-engineer/commit/95f7eb45b052c8efff9c13cb3e1aaed9b73afcd3)|669|

В AI-serial-v2 корневой AGENTS.md вернул 404, в просмотренных деревьях проекта его нет. Применены README.md, production/PRODUCTION_FRAMEWORK.md и VISUAL_STYLE_BIBLE.md. Единица производства — shot в иерархии серии. Визуальная цель — читаемый объёмный герой на живописном фоне. Не изменять утверждённый лист персонажа из-за статуса экспериментального рига. MPE AGENTS.md и docs/governance/SCOPE-CHANGE-CONTROL.md ограничивают работу текущим этапом. Отдельного реестра анимации в деревьях AI Serial не найдено. Новая запись расположена в production/animation. JSON — источник, MD — его представление.

- Studio. main содержит защищённый статический снимок и worker. Доступность сервиса NOT_CHECKED. Ветки feat и feature сохранены без изменений.
- Pilot. codex/pilot-scene-e01-s006, production/pilot-preproduction/results/E01-S006-BLENDER-PREVIEW/E01-S006-KAGGLE-HANDOFF.md описывает provisional control. В MPE CP6_WAN_VACE_CAPABILITY_NOTES.md нет сертификации импорта.
- Kaggle. В AI-Serial-Kaggle-v3-Interim.zip проверены benchmark.json, run_v3.py, baseline_workflow.json, vace-workflow-structure.json и kaggle-output/kaggle-status.txt. Зафиксирована очередь с нулевым выходом. Последующее выполнение NOT_CHECKED. Отдельных веток с именами Kaggle, Wan/VACE, Animation Research в просмотренных списках не обнаружено.
- Character Face, experiments/blender-director/character-face-cp-char-01. .4 — FACE_VALIDATION_REPORT и probe. .5 — EXPRESSION_LIBRARY_VALIDATION и JSON. .6 — LIPSYNC_VALIDATION_REPORT, LIPSYNC_TEST_TIMELINES.json без теста. .7 — ARMAN_CANDIDATES_SPEC. .8 — REUSABLE_CHARACTER_TEMPLATE. .9 — build_animation_demo.py и архив, отдельный отчёт не найден. .10 — CP_CHAR_01_QUALITY_GATE. .11 и .11A — FACIAL_REALISM_VALIDATION и SMILE_ROOT_CAUSE_REPORT с кодом. Файлы V2 перечислены в handoff.
- Архивные JSON master и expressions совпали с GitHub после разбора JSON при разных байтовых хешах. Лист CHARACTER_EXPRESSION_CONTACT_SHEET.png совпал по blob aab6dbf729a417e8b3bd3b4298c45492ff3f60d1. Привязка исходных BLEND к конкретному коммиту NOT_CHECKED.
- Research. До ревью ZIP присутствовал в Library, в проверенных деревьях не найден. Передача в GitHub на входе BLOCKED, восстановлена первым коммитом ревью. Архив в inputs передан без изменений, статусы внутри него исторические. V2 остаётся BLOCKED.

Решение REUSE_COMPONENT. Используются уже существующие Director, шаблон, Studio и форматы. Ценность — выявление ложной приёмки до затрат на повторные кадры. Минимальная проверка — чтение готовых кадров и тест поз. Риск deep change возникнет при замене рига, топологии, контрактов или рабочей версии. Ничего из этого не изменено.
