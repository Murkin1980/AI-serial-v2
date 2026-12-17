# Независимая проверка 67 записей

60 уникальных URL. 53 записи VERIFIED для ограниченного предмета чтения, 14 BLOCKED для непосредственного получения целевого материала. Повторы не дают независимого подтверждения. VERIFIED означает, что доступна указанная страница, публикация, аннотация, код или локальный артефакт. Это не проверка всех заявлений о версии, лицензии, работоспособности или применимости. BLOCKED не означает, что публикация не существует. Поисковые фрагменты не использованы как полный текст.

## Карта первичных результатов

- P1 — аннотация Disney Research о коррекции контура при окклюзии. P2 — PDF о совместной геометрической деформации и blendshapes через PSD. P3 — описание деформеров и проектных компромиссов. P4 — PDF Pixar, раздел 3 о трёх уровнях управления формой рта. Переносить можно принцип разделения задач, а не параметры стилизованной модели.
- S22 — старый адрес PDF теперь ведёт на общий сайт. [Аннотация DigiPro 2015 на SIGGRAPH](https://www.siggraph.org/wp-content/uploads/2025/08/DigiPro-15.html) подтверждает послойную интерполяцию Premo. Реализация закрыта. S10 и S21 — публичные описания FACETS и FLUX, не наборы для Blender.
- S0 — доступный текст урока объясняет независимое управление слева и справа после настройки весов. S26 — история версий, поддержка слотов. P6 и P7 разделяют авторинг рига и работу над шотом. P10 описывает зависимость MPFB от отдельной системы синхронизации. S61 подтверждает удаление старого API.
- S73 — исходное описание переноса с ограничениями в пространстве и времени. P12 — первичная аннотация устранения скольжения при заданных интервалах опоры. В S32 непосредственно проверен код фиксации контакта. Правила применения и лицензии — ANIMATION_KNOWLEDGE_MAP.md.

## CMU • независимая сверка

Прямой запрос CMU и форма 16_30 дали ERR_HTTP2_PROTOCOL_ERROR. Проверен полный [текстовый индекс B. Hahne, версия 1.00 от 20.07.2008](https://github.com/una-dinosauria/cmu-mocap/blob/09a07f54f3bbb58797325f009282d0b2048a2871/cmu-mocap-index-text.txt). Это вторичный указатель. В нём совпали все девять идентификаторов. Состояние байтов оригинальных файлов, их воспроизведение и синхронизация пар не подтверждены.

|ID в индексе|Движение|Описание|Оригинал ASF/AMC, C3D|Перенос|
|---|---|---|---|---|
|13_01|sit on high stool, stand up|VERIFIED|BLOCKED|NOT_CHECKED|
|16_30|walk, 90-degree right turn|VERIFIED|BLOCKED|NOT_CHECKED|
|18_01|walk, shake hands (2 subjects - subject A)|VERIFIED|BLOCKED|NOT_CHECKED|
|18_08|conversation - explain with hand gestures (2 subjects - subject A)|VERIFIED|BLOCKED|NOT_CHECKED|
|19_01|walk, shake hands (2 subjects - subject B)|VERIFIED|BLOCKED|NOT_CHECKED|
|19_08|conversation - explain with hand gestures (2 subjects - subject B)|VERIFIED|BLOCKED|NOT_CHECKED|
|35_01|walk|VERIFIED|BLOCKED|NOT_CHECKED|
|38_03|run around in a circle|VERIFIED|BLOCKED|NOT_CHECKED|
|140_06|Idle|VERIFIED|BLOCKED|NOT_CHECKED|

Для пар сохранять общий таймкод 18 и 19, не выравнивать по длительности независимо. 13_01 относится к высокому табурету, 38_03 — к бегу по окружности. REPORTED по каталогу — скелет ASF с каналами AMC, маркеры C3D, для ряда записей есть превью. Наличие каждого формата на сервере не доказано. Перед переносом сверить порядок осей, единицы, частоту заголовка, rest pose, масштаб и контактные фазы. Вход Director — 16 именованных костей simple_humanoid_v1, отдельная цель Human.rigify. Прямое соответствие ни для одного клипа не установлено.

REPORTED по индексированным условиям CMU — допускается включение в коммерческий продукт, прямая перепродажа данных, включая конверсии, запрещена. До прямой сверки условий с CMU использование в релизе требует отдельного решения. В архив не включены записи CMU. Источник каталога — [CMU Graphics Lab](https://mocap.cs.cmu.edu/).

## Проверка по строкам исходного реестра

|ID|Предмет|Статус|Способ и ограничение|
|---|---|---|---|
|[P1](https://la.disneyresearch.com/publication/user-guided-lip-correction/)|контур губ и окклюзия|VERIFIED|Прямое чтение. |
|[P2](https://media.disneyanimation.com/uploads/production/publication_asset/52/asset/hybridFacialTalk.pdf)|PSD + shapes|VERIFIED|Прямое чтение. |
|[P3](https://www.disneyanimation.com/publications/a-deformer-based-approach-to-facial-rigging/)|компромиссы деформеров|VERIFIED|Прямое чтение. |
|[P4](https://research.pixar.com/docs/2024.SiggraphTalks.HNSZ.pdf)|§3 контроль уголков|VERIFIED|Прямое чтение. |
|[P5](https://studio.blender.org/training/facial-rigging/)|курс, доступное описание|VERIFIED|Страница в браузере. Только доступная программа курса.|
|[P6](https://studio.blender.org/tools/pipeline-overview/rigging)|rigging|VERIFIED|Страница в браузере. |
|[P7](https://studio.blender.org/tools/artist-guide/shot-production/animation)|shot production|VERIFIED|Страница в браузере. |
|[P8](https://studio.blender.org/tools/addons/cloudrig/introduction)|CloudRig|VERIFIED|Страница в браузере. |
|[P9](https://static.makehumancommunity.org/mpfb/docs/index.html)|MPFB документация|VERIFIED|Прямое чтение. |
|[P10](https://static.makehumancommunity.org/mpfb/docs/lipsync/index.html)|15 visemes и зависимость|VERIFIED|Прямое чтение. |
|[P11](https://mocap.cs.cmu.edu/)|CMU условия использования|BLOCKED|Не открыт. Текущий доступ к оригиналам не установлен.|
|[P12](https://graphics.cs.wisc.edu/Papers/2002/KSG02/)|footplant constraints|VERIFIED|Прямое чтение. |
|[P13](https://github.com/DanielSWolf/rhubarb-lip-sync)|CLI recognizers|VERIFIED|Прямое чтение. |
|[P14](https://github.com/scenario-labs/skills)|MIT и каталог навыков|VERIFIED|Прямое чтение. |
|[S0](https://studio.blender.org/training/facial-rigging/lip-zipper/)|Lip zipper после весов|VERIFIED|Страница в браузере. Открытое описание. Полный урок не просмотрен.|
|[S1](https://studio.blender.org/tools/addons/overview)|Перечень инструментов Studio|VERIFIED|Страница в браузере. |
|[S2](https://studio.blender.org/tools/artist-guide/shot-production/animation)|Подготовка shot file|VERIFIED|Страница в браузере. |
|[S4](https://github.com/makehumancommunity/mpfb2/blob/master/LICENSE.md)|Код MPFB GPLv3|VERIFIED|Прямое чтение. |
|[S6](https://docs.blender.org/manual/it/5.0/addons/rigging/rigify/rig_features.html)|Rigify IK/FK|VERIFIED|Страница в браузере. |
|[S7](https://developer.apple.com/documentation/arkit/arfaceanchor/blendshapelocation/mouthclose)|Отдельные jawOpen и mouthClose|VERIFIED|Прямое чтение. Прочитана официальная Markdown-версия.|
|[S10](https://www.wetafx.co.nz/research-and-tech/technology/facets)|FACETS перенос мимики|VERIFIED|Прямое чтение. |
|[S12](https://docs.blender.org/api/current/mathutils.bvhtree.html?highlight=bvh)|BVHTree.overlap|VERIFIED|Страница в браузере. |
|[S13](https://docs.blender.org/manual/ru/5.0/modeling/modifiers/deform/corrective_smooth.html)|Corrective Smooth 5.0|VERIFIED|Страница в браузере. |
|[S16](https://github.com/Rokoko/rokoko-studio-live-blender/blob/master/README.md)|Rokoko Retargeting|VERIFIED|Прямое чтение. |
|[S17](https://www.blender.org/download/requirements/)|Системные требования Blender|BLOCKED|Нет целевого текста. Страница открывается, таблица не получена.|
|[S18](https://docs.blender.org/manual/ru/5.0/advanced/command_line/arguments.html)|Фоновый запуск и Python|VERIFIED|Страница в браузере. |
|[S20](https://www.paulekman.com/facial-action-coding-system/)|FACS|VERIFIED|Прямое чтение. |
|[S21](https://www.ilm.com/facial-capture/)|ILM FLUX|VERIFIED|Прямое чтение. |
|[S22](https://research.dreamworks.com/wp-content/uploads/2018/07/05-pohle-abstract.done-Edited.pdf#page=1)|Premo и слои интерполяции|BLOCKED|Нет целевого текста. PDF перенаправляет в общий раздел. Аннотация проверена отдельно у SIGGRAPH.|
|[S25](https://extensions.blender.org/add-ons/easyweight/)|EasyWeight 1.1.3|VERIFIED|Страница в браузере. |
|[S26](https://extensions.blender.org/add-ons/pose-shape-keys/versions/)|Pose Shape Keys 1.1.1|VERIFIED|Страница в браузере. |
|[S27](https://extensions.blender.org/add-ons/cloudrig/)|CloudRig 2.2.31|VERIFIED|Страница в браузере. |
|[S29](https://github.com/makehumancommunity/mpfb2/issues/258)|Сообщение о проблемах 5.0, не итог проверки|VERIFIED|Прямое чтение. Сообщение пользователя, не доказательство для этой сборки.|
|[S30](https://docs.blender.org/manual/ru/3.6/animation/shape_keys/shape_keys_panel.html)|Относительные формы|VERIFIED|Страница в браузере. |
|[S32](https://github.com/orangeduck/Motion-Matching/blob/main/controller.cpp)|Фиксация контакта в controller.cpp|VERIFIED|Прямое чтение. Код controller.cpp прочитан также через GitHub.|
|[S34](https://github.com/Rokoko/rokoko-studio-live-blender/releases)|История выпусков Rokoko|VERIFIED|Прямое чтение. |
|[S36](https://docs.blender.org/api/4.3/bpy.types.Depsgraph.html)|Вычисленная геометрия|VERIFIED|Страница в браузере. |
|[S39](https://www.blender.org/support/faq/)|Лицензия Blender|BLOCKED|Не открыт. |
|[S41](https://studio.blender.org/tools/pipeline-overview/rigging)|Генерация рига|VERIFIED|Страница в браузере. |
|[S42](https://studio.blender.org/tools/addons/cloudrig/introduction)|CloudRig workflow|VERIFIED|Страница в браузере. |
|[S45](https://mocap.cs.cmu.edu/)|Условия CMU и ограничения перепродажи|BLOCKED|Не открыт. Индексированные условия требуют проверки перед применением.|
|[S50](https://graphics.cs.cmu.edu/nsp/papers/ChangBookChapter2014.pdf#page=1)|Подготовка захвата предмета|BLOCKED|Не открыт. Первичный файл по этому URL не подтверждён.|
|[S51](https://la.disneyresearch.com/publication/realistic-and-interactive-robot-gaze/)|Взгляд, аналогия с робототехникой|VERIFIED|Прямое чтение. |
|[S52](https://graphics.cs.wisc.edu/Papers/2002/KGP02/)|Motion Graphs|VERIFIED|Прямое чтение. |
|[S58](https://github.com/orangeduck/Motion-Matching/blob/main/LICENSE)|MIT для кода|VERIFIED|Прямое чтение. |
|[S60](https://projects.blender.org/blender/blender/pulls/146626)|Удаление legacy Action API|BLOCKED|Не открыт. Изменение независимо подтверждено в S61.|
|[S61](https://docs.blender.org/api/5.0/change_log.html)|Action.fcurves удалён в 5.0|VERIFIED|Страница в браузере. |
|[S62](https://mocap.cs.cmu.edu/search.php)|Idle 140_06 и 140_07|BLOCKED|Не открыт. |
|[S63](https://mocap.cs.cmu.edu/search.php?maincat=1&subcat=1)|Парные записи 18/19|BLOCKED|Не открыт. |
|[S64](https://files.is.tue.mpg.de/black/papers/siggraph14_breathing.pdf#page=1)|Анимация дыхания|VERIFIED|Прямое чтение. Текст PDF по ссылке из индекса.|
|[S65](https://github.com/Rokoko/rokoko-studio-live-blender/blob/master/LICENSE.md)|Текст GPLv3|VERIFIED|Прямое чтение. |
|[S66](https://projects.staging.blender.org/studio/blender-studio-tools/src/branch/feature/multi-repo-support/scripts-blender/addons)|Пути аддонов, staging|BLOCKED|Не открыт. Staging, не эталон выпуска.|
|[S67](https://github.com/scenario-labs/skills)|Описание scenario-blender-animation|VERIFIED|Прямое чтение. Каталог, не тест навыка.|
|[S68](https://docs.blender.org/api/5.0/bpy.types.FCurve.html)|Свойства FCurve|VERIFIED|Страница в браузере. |
|[S69](https://docs.blender.org/manual/en/latest/addons/rigify/index.html)|Лицензия Rigify|VERIFIED|Страница в браузере. |
|[S73](https://graphics.cs.wisc.edu/Papers/1998/Gle98/)|Перенос движения|VERIFIED|Прямое чтение. |
|[S74](https://docs.blender.org/UATEST/manual/en/dev/animation/constraints/transform/limit_rotation.html)|Ограничения поворота|BLOCKED|Не открыт. |
|[S75](https://mocap.cs.cmu.edu/search.php)|35_01, 35_02 и 38_03|BLOCKED|Не открыт. |
|[S76](https://mocap.cs.cmu.edu/search.php)|13_01 и 13_02|BLOCKED|Не открыт. |
|[S77](https://mocap.cs.cmu.edu/search.php?subjectnumber=16&trinum=30)|16_30|BLOCKED|Не открыт. |
|[R](https://github.com/Murkin1980/AI-serial-v2/blob/main/README.md)|канон|VERIFIED|Артефакт или GitHub. |
|[G](https://github.com/Murkin1980/murat-project-engineer/tree/codex/character-face-cp-char-01/experiments/blender-director/character-face-cp-char-01)|см. blobs|VERIFIED|Артефакт или GitHub. |
|[A](https://chatgpt.com/library?file_id=libfile_5d9b25c13dfc8191ac12f860a64fe5eb&account_id=personal)|CP-CHAR-01-MAIN-FILES.zip • MANIFEST.json, reports, master, animation-demo, arman-candidates, expressions|VERIFIED|Артефакт или GitHub. |
|[D](https://chatgpt.com/library?file_id=libfile_50384e14abc48191821a4d753674d8e0&account_id=personal)|blender-director-cp5.8-cp5.11-results-20261216.zip • motion_library.py, build_rig_demo.py, CP5_8_TO_CP5_11_REPORT.md|VERIFIED|Артефакт или GitHub. |
|[L](https://chatgpt.com/library?file_id=libfile_1f86bbca4a188191bbd90bde94e9c68a&account_id=personal)|blender-director-local-results-20261216.zip • CP5_LOCAL_VALIDATION_2026-12-16.md|VERIFIED|Артефакт или GitHub. |
|[V](https://chatgpt.com/library?file_id=libfile_a2ce556f1ed48191aa5b7874804940b4&account_id=personal)|blender-director-preview.mp4|VERIFIED|Артефакт или GitHub. |
|[S34b](https://github.com/Rokoko/rokoko-studio-live-blender/issues/135)|Репорт о Blender 5.0.1, статус исправления UNKNOWN|VERIFIED|Прямое чтение. Проверен тикет, не воспроизведён.|
