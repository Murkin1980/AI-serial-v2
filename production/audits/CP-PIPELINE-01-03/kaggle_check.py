"""Read existing archives only. No notebook execution or contact with Kaggle."""
from zipfile import ZipFile
import hashlib,json,subprocess,sys
from pathlib import Path
root=Path(sys.argv[1])
with ZipFile(root/'AI-Serial-Kaggle-v2-Package.zip') as z:
 b=json.loads(z.read('benchmark.json'))
 assert b['stages']['B']['error']=='B_cold inference timed out'
 assert '17/20' in z.read('kaggle-output/production_B_comfy.log').decode()
 print('B timeout, final recorded step 17/20')
 paths=[p for p in z.namelist() if p.endswith('.mp4')]
 assert len(paths)==7
 for p in paths:
  data=z.read(p)
  a=subprocess.check_output(['ffprobe','-v','error','-of','csv=p=0','-show_entries','stream=width,height,nb_frames,duration,r_frame_rate','-i','pipe:0'],input=data,timeout=12).decode().strip()
  print(p,a,hashlib.sha256(data).hexdigest())
  assert a in ('512,288,16/1,2.062500,33','320,192,16/1,1.062500,17')
with ZipFile(root/'AI-Serial-Kaggle-v3-Interim.zip') as z:
 b=json.loads(z.read('benchmark.json'))
 assert all(t['status']=='NOT_RUN' for t in b['stages'].values())
 print('v3 interim only, no completed B')
