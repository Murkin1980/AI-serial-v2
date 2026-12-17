# 02 / Выбор компонентов
Сравнение по совместимости и стоимости изменения. Производительность не измерялась. TV = OpenTV, Film = OpenFilm, Montage = OpenMontage. Проверенные пути и ограничения в 01 и EXTERNAL-SOURCES-LOCK.json.

|Функция|AI Serial|Внешний вариант|Предпочтение и адаптация|Ограничение|
|---|---|---|---|---|
|Канон и сценарий|Bible + script breakdown|TV adapt_draft_script|Оставить Git, импортировать только черновик|дублирование канона, LLM|
|Планы|PILOT_DIRECTOR_SHOT_LIST|TV batch_build_workflow|маппинг shot_id → nodeId|локальная запись графа|
|Нарезка референса|ручная разметка в доступной выборке|TV analyze_reference|кандидат для локальных разрешённых файлов|FFmpeg, URL выключить|
|Внешность|master sheets, Gemini JSON|TV characterIds, ref_image|оставить master SHA, сверять план|дрейф, цена провайдера|
|Композиция|Blender Director|TV stage_update|Director точнее для текущих поз|разные оси, повторная сцена|
|Материалы|PNG, EXR, JSON|TV import_asset|PNG напрямую, EXR отдельно|потеря точности при конверсии|
|Глубина|EXR контрольные точки|VACE depth|валидировать единицы и маску|нет прямого EXR в TV|
|Поза|neutral-pose-map-v1|Wan prepare_source|проекция суставов → растр конкретного workflow|JSON не видеовход|
|I2V|VIDEO_GENERATION_JOBS|TV first_frame, OpenField generate_video|адаптер свойств модели|кредиты либо VRAM|
|V2V|контракт|TV video-to-video, VACE|выбирать после теста контрольного видео|удалённый GPU|
|ComfyUI|ComfyUI v2 и 7 MP4 T2V|OpenField MCP → HTTP|повторно изучить клиент при наличии сервера|не ставить второй backend|
|Озвучка|синхронная дорожка не подтверждена|TV generateAudio, Montage local voices|разделять голос и анимацию|права голоса и веса|
|Губы|MPFB Visemes|Rhubarb cues, TV lipsync|приоритет Rigify + mapping cues|нет collision solver|
|Монтаж|assemble_video.py|TV stitch_video, Film actions|сохранить FFmpeg, сравнить микс|дубль при простом concat|
|Субтитры|проверенный SRT конвейер не найден|TV buildSrtFromCues|кандидат вместо своего форматтера|проверить шрифты RU/KZ|
|Техконтроль|ffprobe|TV inspect_media|только если добавляет данные к ffprobe|не заменяет просмотр|
|Повтор|test_resume.py, манифесты|TV get_job/run_node, Montage revision|связать ID и hashes|двойная оплата при таймауте|
|Бюджет|нулевой предел|Higgsfield quote|использовать принцип запрета неизвестной цены|исходный порог 5 USD непригоден|
|Плагины|Studio|OpenFilm actionTable|только пример контракта|лишний runtime и доступ|
|Мастер|локальная сборка|TV MP4|сохранить FFmpeg, пересобирать из принятых клипов|проверять fps, цвет и звук|

Не разрабатывать заново FFmpeg concat, парсер списка MCP, извлечение таймингов по монтажным склейкам или генератор SRT до проверки готовых компонентов. Выигрыш от OpenTV должен превысить стоимость установки, изоляции и поддержки. Если inspect_media повторяет ffprobe без экономии действий, исключить сервер из этого шага.
