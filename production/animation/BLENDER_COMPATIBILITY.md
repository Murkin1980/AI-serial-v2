# Совместимость • фактическая граница

VERIFIED. В CHARACTER_MASTER_TEMPLATE.json записаны Blender 4.5.17 LTS и MPFB 2.0.18. В rig-demo-001/control-console-final.txt L1 указан build 2f5ec98689b8 и в rig_manifest.json та же версия. Это проверенная запись о среде запуска Director. Не обнаружено доказательства единого принудительного pin всех окружений. В этом ревью использован только 4.3.2. Он предупредил о риске потери данных при открытии. Пересохранения не было.

|Место|4.5|5.0.1|Следствие|
|---|---|---|---|
|build_cp0111_v2.py L113–114|Action.fcurves присутствует в [API 4.5](https://docs.blender.org/api/4.5/bpy.types.Action.html), проверить слот|Удалено в 5.0 [S61](https://docs.blender.org/api/5.0/change_log.html)|FAILED статическая совместимость при активном Action. В будущем проверить layers, strips, channelbag и слот адресата|
|build_rig_demo.py L199|scene.node_tree использован в исходной схеме|Scene.node_tree изменён, см. S61|Уточнить назначение дерева композитора и связи outputs до переноса|
|L204,209|base_path|Переименован в directory по S61|Сравнить каталоги и семантику имён|
|L301–302|file_slots[0].path|file_slots удалён по S61|FAILED старый путь к RGB/EXR. Нужна проверка фактических файлов|
|render_expression_quality_grid.py, repair_expression_frame.py L9|Настройки Eevee в скриптах|NOT_CHECKED scene.eevee.taa_render_samples|Не предполагать наличие свойства|
|MPFB, Rigify, Lip Sync|Артефакты рига есть, аудиотест отсутствует|NOT_CHECKED. [P10](https://static.makehumancommunity.org/mpfb/docs/lipsync/index.html) предупреждает об исходном расширении|Проверить версии по отдельности. Наличие visemes не означает поддержку языка|

Изменения S61 сверены непосредственно в разделах Action, Scene и CompositorNodeOutputFile. Это проверка API. Запуск 5.0.1 и миграция не проводились. Для будущей диагностики сохранить исходную версию и изолированную копию.
