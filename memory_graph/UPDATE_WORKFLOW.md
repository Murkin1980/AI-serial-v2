# MEMORY GRAPH — UPDATE WORKFLOW

## При мозговом штурме

1. Идея сохраняется в `development/WORKING_DRAFTS/`.
2. Если появляется новый объект — создать node со статусом `WORKING_DRAFT`.
3. Новые связи создать как `WORKING_DRAFT`.
4. Не изменять CANON-edge ради свежей идеи.

## При promotion в screenplay

1. Node/edge получает `SCRIPT_DRAFT`, если он вошёл в screenplay draft.
2. `source_paths` дополняется путём screenplay.
3. Исходный draft сохраняется в sources.
4. Никакой автоматической замены CANON.

## При owner approval / canon promotion

1. Обновить канонические markdown sources.
2. Только после этого повысить соответствующие nodes/edges до `CANON` / `CANON_CONCEPT`.
3. Проверить конфликтующие DRAFT edges.
4. Если старая версия больше не действует — статус `SUPERSEDED`, не удалять.

## При production lock

1. Production scene/asset relations получают `PRODUCTION`.
2. Добавляются Scene / Asset nodes только для реально производимых сущностей.
3. Graph не должен создавать новые сюжетные факты.

## Обязательная синхронизация

После изменений в:
- `AI_SERIAL_BIBLE.md`;
- `BRANCH_TREE.md`;
- `SEASON_01_CONCEPT.md`;
- `characters/`;
- `episodes/`;
- `development/WORKING_DRAFTS/`;

проверить, требуется ли update memory graph.

## Проверки continuity

Перед promotion новой идеи задавать графу:

- Есть ли у персонажа две несовместимые профессии?
- Есть ли два FIRST_APPEARS_IN?
- Есть ли событие раньше причины?
- Есть ли CANON edge, основанный только на draft source?
- Есть ли один персонаж под двумя IDs?
- Есть ли branch relation без divergence event?
- Есть ли screenplay relation, которая конфликтует с Bible?

## Правило минимальности

Не добавлять в граф каждую реплику и каждый предмет.

Добавлять то, что важно для:
- continuity;
- причинности;
- идентичности;
- ветвления;
- институциональной логики;
- production reuse.
