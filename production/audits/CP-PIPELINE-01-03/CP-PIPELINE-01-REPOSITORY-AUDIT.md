# 01 / Пригодность внешних репозиториев
17.12.2026 · статическая выборка · P0 · REUSE_COMPONENT

GitHub вернул все пять проектов. Старый адрес nexu-io/opendesign-tv перенаправляет на nexu-io/opentv (ID 1496612577). Подлинность здесь означает соответствие пути GitHub, файлов и описания проекта. Подписи авторов и бинарных релизов не удостоверялись. Анализируется main, а не код из release asset. Все пути ниже относительно указанного SHA. В EXTERNAL-SOURCES-LOCK.json сохранены история четырёх коммитов, до трёх релизов, до пяти открытых issues без PR, имена тестов и Git blob ID. Пустая выдача не доказывает отсутствие ошибок.

## [nexu-io/opentv](https://github.com/nexu-io/opentv/tree/979c2eb0afb5dcd727b1d38895527fbc0f5c6e78)
979c2eb0afb5dcd727b1d38895527fbc0f5c6e78 · 2026-12-17T08:30:52Z · fix(editor): 支持社区模板远程素材直接合成并提示缺失文件 (OPEND-7525) (#478)
 
Первый релиз в выдаче — v0.1.3-test.3. Открытые обращения — [[Providers] Add BYOK adapters for local & cloud video/image/audio providers (ComfyUI, Replicate, RunPod)](https://github.com/nexu-io/opentv/issues/345), [[3D Sets] Contribute new zero-GPU Rust Sculta 3D white-box sets (.sculta / .glb)](https://github.com/nexu-io/opentv/issues/344).

Apache-2.0. Node >=22.19, TS, SDK 1.32.2, Zod, FFmpeg/ffprobe. mcp/index.ts:22–35 проверяет мост Studio, читает локальную конфигурацию и создаёт tracker. stdio возможен без открытой Studio, HTTP — отдельная поверхность. server/mcp/hosts.ts содержит настройки Codex, Claude и OpenCode. Windows/Linux заявлены. tests/mcp-agent.test.ts сравнивает выдачу и опубликованные инструменты. Свежее исправление касается удалённых материалов шаблонов, релиз тестовый. Локальные операции отделимы от генерации. Поддержка конкретного offline-провайдера не проверена.

## [wexloops/openfield](https://github.com/wexloops/openfield/tree/1c364121cd299da3959d7c8e77e12e9295a37943)
1c364121cd299da3959d7c8e77e12e9295a37943 · 2026-11-03T15:52:53Z · Video: H3 turbo presets on the page and in generate_video (#8)
 
Первый релиз в выдаче — нет в выборке. Открытые обращения — [Idea: one continuous take that follows a story, with a new prompt for every round](https://github.com/wexloops/openfield/issues/9), [Concept: choose model files per slot in Setup instead of in code](https://github.com/wexloops/openfield/issues/7).

MIT. mcp/server.ts:172,318 → mcp/client.ts:13–46 → сервер OpenField → ComfyUI. Клиент использует OPENFIELD_URL и локальные ffmpeg/ffprobe. Есть generate_video и управление пресетами, mcp/bodies.ts формирует запросы, mcp/smoke.ts содержит проверки. Изменения H3, выгрузки моделей и декодирования указывают на активную работу с памятью. Issue #9 — пожелание о непрерывном дубле, не доказанная функция. Node 22+, Python 3.10–3.12, ComfyUI >=0.38, Windows/Linux/WSL, ориентир 24 GB VRAM по README. Локальная схема не требует облачного тарифа при наличии весов. Не считать интерфейс эквивалентом Kaggle.

## [openfilm/openfilm](https://github.com/openfilm/openfilm/tree/9805ce6e8f192032c3327a2e2dbe2272d972859d)
9805ce6e8f192032c3327a2e2dbe2272d972859d · 2026-12-16T17:28:12Z · macOS: show a HEIC photo's picture in the media pane in the desktop app (#685)
 
Первый релиз в выдаче — v0.5.7. Открытые обращения — [在codex网页端制作的视频在桌面端不会同步出现](https://github.com/openfilm/openfilm/issues/692), [claude code可以不登录账号吗](https://github.com/openfilm/openfilm/issues/691).

MIT на уровне корня и packages/openfilm. packages/openfilm/src/mcp-server.mjs:63–70 строит список из actionTable и вызывает runAction. actions.mjs связывает плагины, CLI и MCP. Фактический набор зависит от установленных плагинов. apps/desktop/src/ffmpeg-runtime.mjs и соседний тест относятся к среде монтажа. Последние правки HEIC, Windows и титров. #692 описывает проблему синхронизации. README даёт Node 22.2+ и FFmpeg, desktop Windows/macOS. Linux CLI требует проверки. Монтаж локален по замыслу, внешние плагины могут требовать ключи.

## [synvia-corp/Open-Higgsfield](https://github.com/synvia-corp/Open-Higgsfield/tree/3a97b780d096dff6b6cd51fb0bba018dfbd0594b)
3a97b780d096dff6b6cd51fb0bba018dfbd0594b · 2026-12-15T02:27:29Z · Version 0.1.1 (#63)
 
Первый релиз в выдаче — v0.1.1. Открытые обращения — не возвращены.

MIT. oh.py:307,792 — единая таблица CLI/MCP, обращения к работающему приложению. app.py и requirements.txt — FastAPI, uvicorn, httpx. localgen/wan2gp.py:119 запускает отдельный процесс, localgen/worker.py — локальный путь. Это не подтверждает совместимость с нашим VACE. README заявляет Windows/Linux. В истории обновление установщика и редактора. В дереве main отдельного тестового набора по имени не найдено. Для hosted и облачных моделей учитывать авторизацию и счёт. Установка локального backend на ноутбуке исключена.

## [ashish-frozo/OpenMontage](https://github.com/ashish-frozo/OpenMontage/tree/da43ad3693eba71dad610dd47d01816d48c4205c)
da43ad3693eba71dad610dd47d01816d48c4205c · 2026-11-19T03:46:41Z · feat: add creator studio and production workflows
 
Первый релиз в выдаче — нет в выборке. Открытые обращения — не возвращены.

AGPL-3.0. scripts/content_factory_mcp.py изменяет cwd и sys.path, затем вызывает content_factory/server.py. FastMCP, Python >=3.10 по README, mcp>=1.20,<2. Функции factory_review_scene_plan, factory_revision_plan, factory_preview_revision и factory_save_revision разделяют анализ и запись. tests/voiceover/test_local_tts.py относится к локальному голосу. В истории добавлены Studio и интеграция Pika. Windows/Linux инструкции есть. Работа без ключа заявлена для части маршрутов, полная автономность выпуска не установлена. Рассматривать методику ревизий, исключить перенос кода в закрытый сервис до проверки обязательств.

## Сверка 41
VERIFIED_IN_SOURCE. server/mcp/tools.ts:1022–3531 определяет 36 прямых записей и разворачивает createAdaptMcpTools из server/mcp/adapt-tools.ts (5). Цикл 3860–3861 вызывает registerTool. На строке 3713 scoped добавляет readTurnResult. Упоминание opentv_dsh_open_panel в подсказке не регистрирует дополнительный стандартный метод. Тексты ответов и structuredContent формируются около 3793. Реестр хранит отдельно 41+1. Статическая проекция Zod может отличаться от SDK при обработке неизвестных полей, URL и зависимых параметров. Проверки обработчика обязательны.

## Где заканчиваются возможности OpenTV
- Сценарий и планы. adapt_analyze, adapt_draft_script, adapt_build_workflow работают с источником и версиями. analyze_reference режет референс по сценам и сохраняет reference-shots.json. Извлечение сущностей и characterIds не гарантируют сохранения лица.
- Камера. stage_update принимает Y-up позиции, цели и FOV, build_3d_sculta и render_3d_views обслуживают блокинг. Нет доказательства переноса костей, shape keys или исходного BLEND. При сопоставлении Blender Z-up нужны преобразование базиса и контроль проекции.
- Материалы. import_asset принимает PNG, видео, аудио и JSON как сценарный формат. В списке расширений tools.ts:464–477 EXR отсутствует. NOT_IMPLEMENTED для прямого EXR через данный импорт. Входы first_frame, last_frame, ref_image, video и audio существуют. Отдельных depth/pose handles в проверенной схеме нет.
- Генерация. server/workflows/executor.ts:1883–1901 маршрутизирует изображения, V2V и lipsync, вызывает providers.generateVideo и generateAudio. Реальная поддержка I2V, V2V, TTS и синхронизации зависит от выбранной модели. Прямой ComfyUI/VACE-мост OpenTV NOT_VERIFIED. Отдельного стандартного MCP lipsync нет.
- Монтаж. stitch_video нормализует клипы, принимает дорожки BGM/SFX/voiceover, громкость и смещение. server/media/ffmpeg.ts:117 собирает SRT, executor.ts:1798 учитывает burnSubtitles. У stitch_video нет отдельного параметра SRT. Результат MP4 не подтверждает соответствие требованиям вещания, громкости или цветопередачи.
- Повторы. run_node, get_job, list_jobs, cancel_job, expectedRevision и fingerprint позволяют адресовать работу. Автовосстановление после убийства процесса с защитой от повторного списания NOT_VERIFIED. Не путать с возобновлением загрузки H3.

Для проектов 2–5 stdio/CLI дают потенциальную совместимость Codex, OpenCode и Claude Code через индивидуальную настройку. Прямой приёмочной проверки ни одного клиента нет. DOCUMENTATION_ONLY — заявленные платформы, требования GPU, цены и полнота offline. VERIFIED_BY_TEST относится только к локальным статическим проверкам в verify.log. BLOCKED — производственный вывод и приёмка приватного материала. NOT_VERIFIED — всё за пределами выборки. Отсутствие функции устанавливалось только в конкретном интерфейсе.
