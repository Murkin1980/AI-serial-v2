# Воспроизведение • локально без рендера

Сначала проверить внешний SHA-256 опубликованного ZIP. После распаковки команды выполняются из корня пакета. Требуются Python 3, для геометрии — Blender. Использованный reader 4.3.2. Не пересохранять исходники. Не запускать генераторы из inputs. Встроенные тексты BLEND должны оставаться выключенными.

## Проверки без Blender

```bash
sha256sum -c SHA256SUMS.txt
python -B tests/crosscheck.py
python -B tests/motion.py > /tmp/review-motion.json
diff evidence/motion.json /tmp/review-motion.json
mkdir -p /tmp/anim-review/{examples,tests,scripts}
cp inputs/*LIBRARY.json /tmp/anim-review/examples/
cp inputs/{motion,camera}_library.py /tmp/anim-review/scripts/
cp inputs/test_motion_camera_rig.py /tmp/anim-review/tests/
python -B /tmp/anim-review/tests/test_motion_camera_rig.py -v
```

crosscheck сверяет Git-хеши, сохранённые свидетельства пересечений и параметры движения с экспортом. Успешное выполнение подтверждает наблюдения, включая дефекты. Первичные присланные архивы A/D/L перечислены в SOURCE_VERIFICATION.md. При наличии пяти исходных ZIP в одной папке командой python tests/inspect_archives.py ПАПКА можно повторить инвентаризацию. Включённый CP-ANIM-RESEARCH-01.zip — точная копия. Для Kaggle использован [промежуточный v3](https://chatgpt.com/library?file_id=libfile_0aefc4a033608191b6fc1d1e9d572a23&account_id=personal). Весь массив EXR, кэши, облачные скрипты и чужие публикации не дублированы. Для проверки использованы хеши и выборки. Вложенный MANIFEST.json относится к полному архиву A, в models.tar.zst выбраны только шесть BLEND и этот манифест.

## Чтение исходной сцены

```bash
mkdir -p /tmp/anim-review/models
zstd -dc inputs/models.tar.zst | tar -xf - -C /tmp/anim-review/models
blender -b --factory-startup --disable-autoexec -t 2 --python-exit-code 1 -P tests/read_blend.py -- /tmp/anim-review/models > /tmp/anim-review/read.log
blender -b --factory-startup --disable-autoexec -t 2 /tmp/anim-review/models/animation-demo/FACIAL_ANIMATION_DEMO.blend --python-exit-code 1 -P tests/surface.py > /tmp/anim-review/surface.log
grep '^OBSERVATIONS ' /tmp/anim-review/read.log
grep '^SURFACE ' /tmp/anim-review/surface.log
```

После удаления префикса строки сопоставить JSON с evidence/observed.json и evidence/surface.json. Числа сравнивать с допуском 10⁻⁶, индексы только при совпадении сетки. Изменение версии требует нового протокола. tests/frames.sh принимает пути к FACIAL_ANIMATION_DEMO.mp4 и rig_demo.mp4 и пишет выборки в evidence текущего каталога. Запускать в копии или в пустом каталоге с папкой evidence. Лист sheets.jpg собран из трёх исходных PNG архива A командой montage с сеткой 1×3, геометрией 330x145+1+1. Длительность unittest и пути журналов могут отличаться.

manifest.json перечисляет содержимое без себя и SHA256SUMS.txt. SHA256SUMS.txt включает manifest.json и остальные файлы за исключением самого списка. ZIP не включает собственные байты. Контроль архива опубликован рядом с ним.
