from pathlib import Path
import shutil
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).parent
FRAME_DIR = ROOT / 'frames'
KEY_DIR = ROOT / 'keyframes'
REF_DIR = ROOT / 'references'
for d in (FRAME_DIR, KEY_DIR, REF_DIR):
    d.mkdir(parents=True, exist_ok=True)

REPO = Path(r'C:\Projects\ai-serial-v2')
PILOT = Path(r'C:\Projects\ai-serial-v2-pilot-scene-e01-s006')
SRC = {
    'arman': REPO/'production/characters/arman_seitov/ARMAN_SEITOV_MASTER_CHARACTER_SHEET.jpg',
    'editor': REPO/'production/characters/tv_senior_editor/TV_SENIOR_EDITOR_MASTER_CHARACTER_SHEET.jpg',
    'cleaner': REPO/'production/characters/tv_cleaner/TV_CLEANER_MASTER_CHARACTER_SHEET.jpg',
    'winter': REPO/'production/characters/nurlan_akhmetov/NURLAN_AKHMETOV_WINTER_UNIFORM_REFERENCE.jpg',
    'room': PILOT/'production/environments/env-04_bedroom/ENV-04_BEDROOM_MASTER.jpg',
    'pilot_board': PILOT/'production/pilot-preproduction/results/E01-S006-STORYBOARD.png',
    'cp01_last': REPO/'production/lemo-opuscar-cp01/out/controls/last.png',
    'rgb64': PILOT/'production/pilot-preproduction/results/E01-S006-control-frames-v2/frames/rgb/frame_000064.png',
    'rgb240': PILOT/'production/pilot-preproduction/results/E01-S006-control-frames-v2/frames/rgb/frame_000240.png',
    'rgb416': PILOT/'production/pilot-preproduction/results/E01-S006-control-frames-v2/frames/rgb/frame_000416.png',
}

for src in SRC.values():
    if src.exists():
        shutil.copy2(src, REF_DIR/src.name)

def font(size, bold=False):
    path = r'C:\Windows\Fonts\arialbd.ttf' if bold else r'C:\Windows\Fonts\arial.ttf'
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()

def fit(path, size):
    return ImageOps.fit(Image.open(path).convert('RGB'), size, method=Image.Resampling.LANCZOS)

def wrap(draw, text, xy, max_width, fnt, fill, gap=5):
    x, y = xy
    line = ''
    for word in text.split():
        test = (line + ' ' + word).strip()
        if draw.textlength(test, font=fnt) > max_width and line:
            draw.text((x, y), line, font=fnt, fill=fill)
            y += fnt.size + gap
            line = word
        else:
            line = test
    if line:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y

PLANS = [
 ('SH01','E01-S001','00:00–00:02.5','WIDE / SERVICE EXIT','aide, driver, guard','winter','Government exit and snow are missing final art. Real winter costume reference shown.'),
 ('SH02','E01-S001','00:02.5–00:05','MEDIUM / REAR SEAT','aide','winter','Folder enters the car; aide/vehicle plate still missing.'),
 ('SH03','E01-S001','00:05–00:07','INSERT CHAIN','aide, driver','arman','Phone, folder and watch are prop gaps; identity board used as lighting reference.'),
 ('SH04','E01-S002','00:07–00:10','WIDE / INTERSECTION','aide, drivers, daughter, extras','pilot_board','Existing E01-S006 blocking frame is not an accident plate; collision art missing.'),
 ('SH05','E01-S002','00:10–00:12','TIGHT INSERT','aide','arman','Watch/folder prop gap; character reference is real and unchanged.'),
 ('SH06','E01-S003','00:12–00:14.5','LOCKED DESK','editor, courier off-screen','editor','Approved editor master used; ENV-03 and envelope art missing.'),
 ('SH07','E01-S003','00:14.5–00:17','OBJECTIVE INSERT','none','editor','Editor reference plate supports the desk action; official envelope must be generated.'),
 ('SH08','E01-S004','00:17–00:19','CLOSE HAND','cleaner','cleaner','Approved cleaner master used; newsroom plate and action pose missing.'),
 ('SH09','E01-S004','00:19–00:21','LOW INSERT','cleaner','cleaner','Real cleaner reference plus prior control board; no slow-motion cue.'),
 ('SH10','E01-S005','00:21–00:23.5','MEDIUM PUSH','young producer','editor','No approved producer plate; editor reference is explicitly not the producer.'),
 ('SH11','E01-S005','00:23.5–00:26','CLOSE DOCUMENT','young producer','editor','Document/phone/producer images missing; text remains partial per canon.'),
 ('SH12','E01-S006','00:26–00:28','PHONE TO FACE','Arman','room','ENV-04 bedroom master reused; Arman master unchanged.'),
 ('SH13','E01-S006','00:28–00:30','MEDIUM / DOLLY','Arman, producer V.O.','rgb240','Existing provisional Blender control evidence reused; full scene remains blocked.'),
]

IMAGE_MAP = {
 'winter':['winter','arman'], 'arman':['arman','cp01_last'], 'pilot_board':['pilot_board','rgb64'],
 'editor':['editor','arman'], 'cleaner':['cleaner','editor'], 'room':['room','arman'], 'rgb240':['rgb240','rgb416']
}

def make_panel(shot, scene, timing, comp, chars, source_key, note):
    width, height = 1280, 720
    image = Image.new('RGB', (width, height), (10, 16, 28))
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 840, height), fill=(27, 35, 48))
    draw.rectangle((840, 0, width, height), fill=(8, 12, 22))
    for i, key in enumerate(IMAGE_MAP[source_key]):
        src = SRC[key]
        if not src.exists():
            continue
        x, y = 24 + i * 408, 76
        tile = fit(src, (400, 540))
        image.paste(tile, (x, y))
        draw.rectangle((x, y, x + 400, y + 540), outline=(118, 168, 198), width=2)
        draw.rectangle((x, y + 505, x + 400, y + 540), fill=(0, 0, 0))
        draw.text((x + 10, y + 512), 'REFERENCE: ' + key, font=font(18, True), fill=(225, 240, 248))
    draw.text((24, 20), f'{shot}  •  {scene}  •  {timing}', font=font(28, True), fill=(255, 234, 155))
    draw.text((860, 35), comp, font=font(30, True), fill=(255, 255, 255))
    y = 95
    draw.text((860, y), 'CHARACTERS', font=font(17, True), fill=(106, 222, 245)); y += 30
    y = wrap(draw, chars, (860, y), 365, font(22), (230, 238, 244)); y += 22
    draw.text((860, y), 'STATUS', font=font(17, True), fill=(255, 130, 130)); y += 30
    status = 'PROVISIONAL CONTROL / REUSE EXISTING' if scene == 'E01-S006' else 'REFERENCE MONTAGE / FINAL ART MISSING'
    y = wrap(draw, status, (860, y), 365, font(22, True), (255, 210, 150)); y += 25
    draw.text((860, y), 'DIRECTING NOTE', font=font(17, True), fill=(106, 222, 245)); y += 30
    wrap(draw, note, (860, y), 365, font(20), (210, 220, 230), 8)
    draw.line((860, 600, 1240, 600), fill=(70, 92, 112), width=2)
    draw.text((860, 620), 'OWNER REVIEW REQUIRED', font=font(18, True), fill=(255, 234, 155))
    image.save(FRAME_DIR / f'{shot}.png')

for plan in PLANS:
    make_panel(*plan)

for out_name, source_name in [('KEY-0000.png', 'SH01'), ('KEY-0002.5.png', 'SH02'), ('KEY-0005.png', 'SH03')]:
    shutil.copy2(FRAME_DIR / f'{source_name}.png', KEY_DIR / out_name)

sheet = Image.new('RGB', (1200, 1000), (7, 10, 18))
draw = ImageDraw.Draw(sheet)
for i, (shot, *_rest) in enumerate(PLANS):
    x, y = (i % 3) * 400, (i // 3) * 220
    thumb = fit(FRAME_DIR / f'{shot}.png', (400, 225))
    sheet.paste(thumb, (x, y))
    draw.rectangle((x, y, x + 400, y + 225), outline=(95, 150, 180), width=2)
    draw.text((x + 10, y + 8), shot, font=font(22, True), fill=(255, 234, 155))
sheet.save(ROOT / 'AI-SERIAL-CP-LEMO-02-STORYBOARD.png')
print(f'created {len(PLANS)} frames, 3 keyframes and contact sheet')
