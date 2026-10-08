# MEMORY GRAPH SCHEMA

## 1. Node

Минимальная форма:

```json
{
  "id": "char.arman_seitov",
  "type": "Character",
  "name": "Арман Сейтов",
  "status": "CANON",
  "source_paths": ["AI_SERIAL_BIBLE.md"]
}
```

## 2. Допустимые node types

- `Series`
- `Season`
- `Episode`
- `Branch`
- `Character`
- `Event`
- `DivergenceEvent`
- `Institution`
- `LawPolicy`
- `Organization`
- `Location`
- `Scene`
- `WorkingDraft`
- `CanonSource`
- `ProductionSource`
- `Asset`

Новый type добавляется только если существующие типы реально не подходят.

## 3. Статусы

- `CANON` — утверждено.
- `CANON_CONCEPT` — утверждена концепция, детали ещё развиваются.
- `SCRIPT_DRAFT` — существует сценарный draft, но нет final production lock.
- `WORKING_DRAFT` — мозговой штурм / staging layer.
- `PRODUCTION` — утверждено для production.
- `SUPERSEDED` — историческая версия, больше не активна.
- `HOLD` — сохранено, но не развивается сейчас.

Нельзя автоматически повышать статус.

## 4. Relation

```json
{
  "id": "rel.arman.appears.e01",
  "from": "char.arman_seitov",
  "type": "APPEARS_IN",
  "to": "ep.s01e01.seven_minutes",
  "status": "CANON",
  "source_paths": ["AI_SERIAL_BIBLE.md"]
}
```

## 5. Базовые relation types

### Story presence
- `APPEARS_IN`
- `FIRST_APPEARS_IN`
- `CENTRAL_TO`
- `OBSERVES`
- `INVESTIGATES`

### Causality
- `CAUSES`
- `ENABLES`
- `TRIGGERS`
- `AMPLIFIES`
- `BLOCKS`
- `DERIVES_FROM`

### Timeline / branch
- `PART_OF_BRANCH`
- `DIVERGES_FROM`
- `PRECEDES`
- `FOLLOWS`

### Character
- `ALLY_OF`
- `OPPONENT_OF`
- `WORKS_FOR`
- `MENTORED_BY`
- `FAMILY_OF`
- `KNOWS`

### Institution / law
- `CREATES_RULE`
- `PROTECTED_BY`
- `CHALLENGES`
- `INTERPRETS`
- `LOBBIES_FOR`
- `REGULATES`

### Development
- `SEEDS`
- `PROMOTED_TO`
- `SOURCE_OF_TRUTH_FOR`
- `SUPERSEDES`

## 6. Stable ID convention

```text
series.ai_serial
season.s01
ep.s01e01.seven_minutes
branch.root
branch.b01.technocrats
char.arman_seitov
char.aidar
char.shynara
event.e03.first_jv_case
law.e03.investor_jv_protection
draft.e03.investor_jv_privilege
source.ai_serial_bible
```

ID не меняется из-за переименования отображаемого имени.

## 7. Draft isolation

DRAFT-edge не может считаться канонической связью только потому, что оба его node являются CANON.

Пример:

```text
char.aidar --FIRST_APPEARS_IN[DRAFT]--> ep.s01e01
```

Айдар может быть каноническим персонажем E02, но его появление в пилоте остаётся DRAFT до promotion.

## 8. Evidence rule

Любой значимый edge должен ссылаться минимум на один `source_path`.

Для спорной связи можно дополнительно хранить:
- `notes`;
- `scene_ids`;
- `year`;
- `branch_id`.

## 9. Graph is an index

Длинные тексты не переносить в JSON.

Graph отвечает:
- кто?
- где?
- когда?
- с кем связан?
- что вызвал?
- какой статус?
- где первоисточник?

Сценарий отвечает:
- как именно это драматургически происходит.
