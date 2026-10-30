# AI SERIAL — PRODUCTION FRAMEWORK

**Статус:** канонический production framework  
**Назначение:** единый производственный каркас для всех серий.

Главный принцип: сценарий не переписывается с нуля под каждую серию. Используется один и тот же производственный скелет, а меняются содержательные блоки.

---

# 1. Иерархия производства

```
SEASON
  → EPISODE
    → ACT
      → SCENE
        → SHOT
          → ASSETS / SOUND / LIGHT / COSTUME / VFX
```

---

# 2. Уровень EPISODE

Для каждой серии фиксировать:

- название;
- номер;
- год/период;
- хронометраж;
- политический персонаж;
- возраст Армана;
- состояние семьи Армана;
- основной butterfly event;
- A-story;
- B-story;
- C-story;
- визуальная тема;
- цветовая/световая логика;
- повторяющиеся визуальные мотивы;
- финальный causal reveal;
- список актов;
- список сцен;
- обязательные continuity hooks из прошлых серий;
- какие элементы передаются в следующую серию.

---

# 3. Уровень SCENE

Каждая сцена оформляется одинаково.

## Scene ID
Формат:
`E01-S001`

## Dramatic purpose
Зачем сцена существует.

## Location
Точная локация.

## Time
Время суток + точное время, если критично.

## Timeline
Когда это происходит относительно предыдущей сцены.

## Characters
Кто присутствует.

## Extras
Массовка / фоновые персонажи.

## Environment
- архитектура;
- мебель;
- техника;
- погода;
- состояние пространства;
- визуальные следы времени/эпохи;
- что движется в фоне;
- что должно быть слышно.

## Atmosphere
Одно-два предложения про эмоциональное ощущение сцены.

## Costume
Для каждого ключевого персонажа:
- базовый образ;
- состояние одежды;
- что меняется относительно предыдущей сцены;
- предметы, важные для continuity.

## Hair / Makeup / Physical state
- усталость;
- холод;
- пот;
- рана;
- бессонная ночь;
- возрастные изменения;
- и т.д.

## Props
Все предметы, которые участвуют в действии.

## Action
Пошаговое физическое действие сцены.

## Dialogue
Финальные реплики.

## Subtext
Что персонажи на самом деле хотят/скрывают.

## Information state
Что каждый персонаж знает в начале и в конце сцены.

## Butterfly function
Как эта сцена изменяет причинную цепочку.

## Visual motif
Повторяющийся визуальный образ, если есть.

## Sound
- диалог;
- room tone;
- музыка;
- шум улицы;
- техника;
- телефон;
- радио/ТВ;
- переходы.

## Lighting
- источник;
- температура;
- контраст;
- мотивированность.

## Camera intent
Не конкретные шоты, а драматургическая логика камеры:
- наблюдаем;
- давим;
- скрываем;
- раскрываем;
- создаём дистанцию;
- приближаемся к герою.

## Transition in
Как входим в сцену.

## Transition out
Как выходим.

## Production notes
- сложность;
- массовка;
- автомобиль;
- разрешения;
- VFX;
- экранная графика;
- historical recreation;
- потенциальная генеративная/виртуальная сцена.

## Continuity
Что обязательно совпадает с соседними сценами.

---

# 4. Уровень SHOT

После утверждения сцены создаётся shot list.

Формат ID:
`E01-S001-SH01`

Для каждого шота:

- shot ID;
- scene ID;
- action/dialogue moment;
- shot size;
- camera angle;
- camera position;
- camera movement;
- lens/look;
- duration estimate;
- subject;
- foreground;
- background;
- focus / depth of field;
- lighting note;
- sound note;
- prop/action cue;
- transition;
- storyboard frame;
- VFX/compositing note;
- take priority: MUST / SHOULD / OPTIONAL.

---

# 5. Storyboard panel

Каждый storyboard panel должен содержать:

- Shot ID;
- кадр/иллюстрацию;
- краткое действие;
- движение камеры стрелками или текстом;
- движение персонажа;
- диалог/ключевую реплику;
- звук;
- приблизительную длительность;
- continuity note.

Один storyboard panel не обязан равняться одному монтажному кадру, но Shot ID должен оставаться однозначным.

---

# 6. Постоянный визуальный язык сериала

## Политика
Не героизировать кабинеты.
Камера должна показывать, что политические решения принимаются обычными людьми в обычных физических пространствах.

## Теория хаоса
Малые причины снимать крупнее, чем зритель ожидает:
- часы;
- телефон;
- документ;
- курсор;
- конверт;
- рука;
- игрушка;
- дверная ручка;
- непрочитанное сообщение.

Большие последствия можно показывать шире:
- площадь;
- очередь;
- транспорт;
- толпа;
- рынок;
- редакция;
- карта.

## Арман
Камера постепенно меняет отношение к нему по сезону:
- ранние серии: ближе, нервнее, субъективнее;
- поздние серии: спокойнее, шире, больше наблюдения и исторической дистанции.

## Информационные сцены
Не показывать новости только через говорящую голову.
Использовать:
- экран;
- телефон;
- печать;
- разговор в коридоре;
- реакцию человека;
- последствия новости.

---

# 7. Reusable scene archetypes

Чтобы не изобретать структуру каждый раз, используются типовые блоки:

### A. SMALL ACCIDENT
Малое событие, которое никто не считает важным.

### B. INFORMATION LEAK
Информация попадает не туда/не вовремя.

### C. PRIVATE DECISION
Персонаж принимает маленькое решение без понимания последствий.

### D. REACTION CHAIN
Другие начинают реагировать не на реальность, а на чужую реакцию.

### E. PUBLIC ANNOUNCEMENT
Официальное событие происходит внутри уже изменившейся среды.

### F. HUMAN CONSEQUENCE
Большое событие отражается на одной семье/человеке.

### G. SECOND ERROR
Новая случайность усиливает ветку.

### H. POINT OF NO RETURN
Система перестаёт подчиняться простому возврату к исходной точке.

### I. CAUSAL REVEAL
Финал возвращает зрителя к малой причине.

Эти архетипы можно переставлять и комбинировать, но почти каждая серия должна иметь минимум A/C/D/F/H/I.

---

# 8. WORKING DRAFT GATE

До начала production действует обязательный staging workflow:

```text
BRAINSTORM
→ WORKING DRAFT
→ OWNER REVIEW
→ CANON PROMOTION
→ PRODUCTION
```

Полные правила: `development/SCRIPT_DEVELOPMENT_WORKFLOW.md`.

Нельзя запускать Scene Map / Storyboard / Asset generation по свежей идее, пока она не промотирована в канон.

# 9. Workflow серии

0. Working Draft → Owner Review → Canon Promotion
1. Season timeline
2. Episode concept
3. Character roster update
4. Beat sheet
5. Scene map
6. Detailed scene sheets
7. Dialogue polish
8. Production breakdown
9. Shot list
10. Storyboard
11. Asset list
12. Production schedule
13. Edit map

Нельзя переходить к storyboard, пока Scene Map не утверждён.
Нельзя детализировать camera coverage, пока не утверждена драматургическая функция сцены.

# 10. Era / Period Accuracy Gate

Перед описанием окружения, реквизита, техники, одежды и интерфейсов для любой сцены обязательно проверить временные рамки сценария.

Для каждой сцены зафиксировать:
- календарный год;
- при необходимости месяц/сезон;
- страну и город;
- технологический уровень конкретной эпохи;
- доступные тогда бытовые и профессиональные устройства;
- типичные автомобили;
- телевизоры и компьютерные мониторы;
- телефоны;
- носители информации;
- интерфейсы ПО и операционных систем;
- мебель и офисное оборудование;
- одежду, причёски и аксессуары;
- наружную рекламу, вывески и типографику;
- архитектурные объекты, которые уже существовали на этот момент;
- государственную символику и реальные названия учреждений соответствующего периода.

## Жёсткое правило

Нельзя помещать в сцену предмет, технологию, интерфейс, автомобиль, здание или визуальный элемент, который появился позже указанного года, если это не является отдельно утверждённой частью альтернативной истории.

Если действие происходит в альтернативной реальности, сначала разделять:
1. **что изменилось из-за нашей развилки**;
2. **что осталось таким же, как в реальной истории**.

Альтернативная политика сама по себе не означает автоматически более современные гаджеты, транспорт или архитектуру.

## Для генерации изображений

Любой prompt на environment / storyboard frame обязан содержать временной якорь, например:

> Kazakhstan, Astana, year 2000, period-accurate government office, CRT computer monitors, late-1990s/early-2000s office telephones, paper folders, no flat-panel displays, no smartphones, no modern LED screens.

## Проверка перед утверждением кадра

Перед фиксацией storyboard frame проверить:
- нет ли анахроничной техники;
- нет ли слишком современных экранов;
- нет ли смартфонов до их времени;
- нет ли автомобилей более поздних поколений;
- соответствует ли мебель эпохе;
- соответствует ли одежда эпохе;
- соответствует ли городской skyline конкретному году;
- соответствует ли визуальная среда Казахстану того периода.

Если есть сомнение по конкретному предмету — сначала проверить историческую доступность, потом включать его в сцену.


# 11. AI Animation / Previs Pipeline

Этот слой расширяет production workflow сериала и не заменяет существующие Scene / Shot / Storyboard / Assets этапы.

## 10.1 Asset-first principle

До генерации движения фиксируются reusable assets:
- character sheet;
- costume / appearance state;
- ключевой реквизит;
- environment reference;
- транспорт;
- другие визуальные элементы, которые должны повторяться между шотами.

Повторяющийся персонаж, объект или локация должен по возможности иметь единый reference source of truth.

## 10.2 Storyboard as control layer

Storyboard для сложного шота описывает не только композицию, но и:
- action;
- camera movement;
- timing / паузы;
- положение персонажей и объектов;
- ключевые continuity constraints.

Storyboard является управляющим слоем для последующей генерации, а не только иллюстрацией.

## 10.3 Shot-level routing

Не все шоты проходят через один и тот же pipeline.

### Simple shot
```
Storyboard / Reference
        ↓
AI video generation
        ↓
Shot review
```

### Complex shot

Если шоту требуется точная постановка пространства, камеры или действия:

```
Storyboard / Reference
        ↓
Blender previs / blockout
        ↓
Camera + staging validation
        ↓
AI video generation
        ↓
Shot review
```

Blender в этом workflow используется прежде всего как инструмент previs и контроля постановки, а не как обязательный инструмент финального рендера всего сериала.

## 10.4 Complexity routing

Blender previs рекомендуется для:
- сложной траектории камеры;
- транспорта и погонь;
- нескольких одновременно движущихся персонажей;
- сложной геометрии пространства;
- stunt / physical comedy;
- сцен, где важны точные расстояния и blocking.

Простые разговорные, атмосферные и наблюдательные шоты не должны усложняться Blender-прослойкой без production benefit.

## 10.5 Critical action test

Перед полноценным производством сложного шота сначала проверяется самое маленькое, но драматургически критичное действие.

Примеры:
- взгляд → пауза → реакция;
- рука берёт предмет;
- персонаж замечает информацию;
- короткая физическая реакция;
- передача предмета;
- открытие двери / нажатие кнопки.

Если критическое действие не получается стабильно, шот пересобирается до дорогой/длинной генерации.

## 10.6 Consistency Gate before animation

Перед video generation проверить:
- character identity;
- costume continuity;
- location continuity;
- props;
- lighting intent;
- camera intent;
- temporal / era accuracy;
- соответствие storyboard.

Только после прохождения gate шот передаётся в animation generation.

## 10.7 Review / regeneration loop

Первый AI-video результат считается take, а не финалом.

Рабочий цикл:
```
Storyboard
   ↓
Reference / Previs
   ↓
Generation
   ↓
Shot Review
   ↓
Fix / Regenerate
   ↓
Approved Take
```

При исправлении сначала менять минимальное количество переменных, необходимое для устранения проблемы.

## 10.8 Production rule

Не копировать внешний animation pipeline целиком ради инструмента. Инструменты выбираются на уровне конкретного shot requirement.

Цель — сохранять единый production framework сериала при возможности использовать разные generation / previs tools под конкретный тип шота.

---

# 12. Updated workflow серии

С учётом AI animation / previs pipeline полный workflow:

1. Season timeline
2. Episode concept
3. Character roster update
4. Beat sheet
5. Scene map
6. Detailed scene sheets
7. Dialogue polish
8. Production breakdown
9. Shot list
10. Storyboard
11. Asset / Consistency Gate
12. Shot routing: Simple / Complex
13. Blender previs — только для Complex shots
14. AI video generation
15. Shot review
16. Fix / Regenerate
17. Production schedule
18. Edit map

Storyboard и shot intent остаются источником правды; AI generation не должен самовольно менять драматургическую функцию сцены.


# Blender Previs → ComfyUI → Video Generation Pipeline

## Purpose

Для сложных AI-video шотов Blender используется не как обязательный финальный renderer, а как **motion / geometry control layer**.

Цель rough previs:
- зафиксировать blocking;
- задать траектории персонажей;
- задать движение транспорта;
- проверить столкновения и расстояния;
- задать camera path;
- задать timing ключевых действий;
- сохранить spatial continuity между соседними шотами.

Финальное качество геометрии и материалов Blender не требуется, если rough scene уже корректно задаёт движение и пространство.

## Core pipeline

```
APPROVED ASSETS
characters / environments / vehicles / props
            ↓
        SHOT LIST
            ↓
    COMPLEXITY ROUTING
       ↓            ↓
    SIMPLE        COMPLEX
       ↓            ↓
 reference      Blender rough previs
 frames             ↓
       \        control extraction
        \       depth / pose / edges /
         \      normals / motion video
          \          ↓
             COMFYUI
                ↓
       VIDEO MODEL ROUTING
   Seedance / other approved model
                ↓
           VIDEO TAKE
                ↓
             REVIEW
                ↓
        FIX / REGENERATE
                ↓
          APPROVED TAKE
```

## Blender rough previs rule

Для complex shot допускается использовать:
- low-poly персонажей;
- proxy meshes;
- простые boxes вместо мебели;
- rough vehicle geometry;
- flat / diagnostic materials;
- simplified environment;
- basic lights;
- viewport render или playblast.

Главное — не красота Blender-сцены, а:
- правильная геометрия;
- правильный blocking;
- правильная камера;
- правильные дистанции;
- правильный timing;
- правильная последовательность действий.

## Control extraction

Из Blender/previs допускается извлекать и использовать как control inputs:

- depth sequence;
- pose / skeleton sequence;
- edge / canny sequence;
- lineart;
- normals;
- mask / segmentation layers;
- raw previs video as motion reference;
- camera motion reference;
- first frame;
- last frame.

Не все control layers обязательны одновременно.

Для каждого shot выбирается минимальный набор, который реально улучшает стабильность.

## ComfyUI role

ComfyUI является **production router / orchestration layer** между approved assets, rough previs и video generation model.

ComfyUI workflow может:
- загрузить character master;
- загрузить environment master;
- загрузить vehicle / prop reference;
- загрузить Blender previs;
- извлечь control layers;
- собрать first / last frame;
- передать motion/reference inputs в выбранную video model;
- сохранить generation metadata;
- сохранить промежуточные frames;
- сохранить take ID;
- вернуть output в shot folder.

Workflow JSON должен храниться в GitHub рядом с production manifests или в централизованной папке workflows.

## Shot routing rule

### Simple shot

Blender не используется, если shot можно стабильно получить через:
- character master;
- environment master;
- storyboard frame;
- first / last frame;
- reference image;
- short prompt.

Примеры:
- статичный диалог;
- reaction shot;
- close-up;
- атмосферный establishing shot;
- простое движение камеры;
- человек сидит / стоит / смотрит.

### Complex shot

Blender previs рекомендуется или обязателен, если есть:
- сложная траектория камеры;
- транспорт;
- ДТП;
- несколько движущихся персонажей;
- crowd blocking;
- полиция / толпа;
- передача предметов;
- точное движение рук;
- взаимодействие персонажа с автомобилем;
- сложное открытие двери;
- coordinated movement;
- важные пространственные расстояния;
- stunt / physical action;
- shot, где ошибка геометрии ломает монтажную continuity.

## Pilot examples

### E01-S002 — ДТП

Blender defines:
- black government Mercedes;
- white Lada;
- road geometry;
- approach speeds;
- braking;
- collision positions;
- camera path.

Then:
- previs → depth / motion reference;
- approved vehicle masters + ENV road reference;
- ComfyUI → video model;
- review collision readability and continuity.

### E01-S038–S041 — ЦИК / полиция / толпа

Blender defines:
- CEC square layout;
- police line;
- Nurlan position;
- crowd zones;
- bottle trajectory;
- shield movement;
- fall / panic chain;
- camera movement.

Then:
- previs → depth / pose / masks / motion reference;
- character masters + ENV-18;
- ComfyUI → video model;
- review crowd continuity and causal readability.

## Continuity rule across short clips

Соседние video clips не должны генерироваться как независимые ролики без общего контроля.

Для связанных shots использовать:
- approved character masters;
- approved environment master;
- same costume state;
- same prop state;
- same vehicle state;
- matching lighting state;
- previous approved shot last frame as next shot reference where useful;
- first/last frame controls;
- consistent camera-side / screen direction;
- shared Blender spatial master for complex sequences.

## Reproducibility metadata

Для каждого generated take фиксировать:

- Shot ID;
- source assets;
- Blender file + version / commit;
- previs file;
- control layers used;
- ComfyUI workflow JSON;
- ComfyUI workflow version / commit;
- video model;
- model version;
- prompt;
- negative prompt if used;
- seed if available;
- generation ID;
- reference images;
- reference video;
- first frame;
- last frame;
- duration;
- FPS;
- resolution;
- take number;
- review verdict;
- approved output path.

## Repository structure addition

```
production/
  workflows/
    comfyui/
      README.md
      <workflow_name>.json
  previs/
    E01/
      E01-S###/
        scene.blend
        PREVIS.mp4
        depth/
        pose/
        edges/
        masks/
  shots/
    E01-S###/
      SHOT_MANIFEST.yaml
      storyboard/
      refs/
      takes/
      approved/
```

## Critical rule

**Do not overbuild Blender.**

Если rough proxy scene уже задаёт нужное движение, геометрию и камеру — она достаточна.

AI video model отвечает за финальную визуальную интерпретацию.

Blender отвечает за:
- space;
- motion;
- camera;
- timing;
- blocking.

ComfyUI отвечает за:
- routing;
- preprocessing;
- control assembly;
- model invocation;
- metadata capture.

Video model отвечает за:
- final appearance;
- temporal synthesis;
- rendering of approved visual language.

## Production decision

Для AI Serial утверждён принцип:

> **Simple shots → direct reference-based generation.**  
> **Complex shots → Blender rough previs → ComfyUI control pipeline → video generation.**

Это является стандартным routing rule пилота и может расширяться для следующих эпизодов без замены общей production architecture.


# Character Folder Contract

Every approved character folder under `production/characters/<slug>/` MUST contain:

```
production/characters/<slug>/
  README.md
  CHARACTER.md
  *_MASTER_CHARACTER_SHEET.*
  [optional costume / expression / age-state references]
```

## README.md
Short production index:
- stable character ID;
- canonical name;
- age / role;
- approved asset filenames;
- hard identity anchors;
- continuity warnings.

## CHARACTER.md
Detailed character description placed physically beside the image assets.

It must include, where applicable:
- canonical role and episode function;
- age;
- ethnicity / visual type if approved;
- face and body description;
- hairstyle;
- costume;
- hard identity anchors;
- visual anchors;
- personality;
- behavioral traits;
- speech pattern;
- dramatic function;
- relationships;
- continuity locks;
- costume states;
- aging rules;
- production notes;
- prohibitions / anti-reference.

## Rule

A character visual asset is not considered production-complete until its folder contains both:
1. approved master image;
2. detailed `CHARACTER.md`.

The root `characters/*.md` dossier remains the canonical narrative source.
The production-side `CHARACTER.md` is the colocated production copy used by image/video generation pipelines.


## Automatic Approved-Character Registration Rule

When the owner submits a character sheet and the production review verdict is **APPROVED**, registration is automatic.

No separate “фиксируй” command is required.

Immediately after APPROVED:
1. create or update the canonical dossier under `characters/`;
2. create/update `production/characters/<slug>/README.md`;
3. create/update colocated `production/characters/<slug>/CHARACTER.md`;
4. reserve or synchronize the stable `*_MASTER_CHARACTER_SHEET.*` path;
5. register hard identity / costume / prop anchors;
6. update `production/E01_ASSET_MANIFEST.md` or the relevant episode manifest;
7. update `memory_graph/entities.json`;
8. update `memory_graph/relations.json`;
9. if the binary was manually uploaded under a temporary filename, rename it to the stable master filename as soon as it appears in the folder.

**APPROVED = register immediately.**
