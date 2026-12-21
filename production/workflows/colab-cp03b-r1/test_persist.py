"""CPU-only smoke test; no GPU or credentials."""
import json, pathlib, subprocess, tempfile, zipfile
from persist import digest, persist
with tempfile.TemporaryDirectory() as d:
    p=pathlib.Path(d)
    local,remote=p/'local',p/'drive'
    local.mkdir();remote.mkdir()
    stage='B_cold'
    subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i','color=s=832x480:r=16','-frames:v','49','-c:v','libx264',str(local/(stage+'.mp4'))],check=True)
    for suffix in ('_telemetry.json','_events.json','_model_events.json','_ffmpeg.log'):
        (local/(stage+suffix)).write_text('[]')
    (local/'production_B_comfy.log').write_text('test')
    data=local/'benchmark.json'
    data.write_text(json.dumps({'stages':{stage:{'status':'PASS'}}}))
    persist(local,remote,stage,pack=True)
    assert digest(local/(stage+'.mp4'))==digest(remote/(stage+'.mp4'))
    archive=remote/'AI-Serial-Colab-CP03B-R1.zip'
    with zipfile.ZipFile(archive) as z:
        assert not z.testzip() and stage+'.mp4' in z.namelist()
    data.write_text(json.dumps({'stages':{stage:{'status':'FAIL'}}}))
    try:
        persist(local,remote,stage)
    except ValueError:
        pass
    else:
        raise AssertionError('Missing failure guard')
    print('PASS: CPU atomic persistence, FFprobe, checksums, ZIP, failure guard')
