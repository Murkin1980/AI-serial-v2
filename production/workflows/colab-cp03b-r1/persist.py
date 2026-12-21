"""Atomic Drive copies with byte-for-byte readback and portable ZIP."""
import hashlib, json, os, shutil, subprocess, zipfile
from pathlib import Path
def digest(path):
 with open(path,'rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def replace_verified(src,dst):
 src,dst=Path(src),Path(dst)
 if dst.exists() and digest(src)==digest(dst):
  return digest(src)
 temp=dst.with_name(dst.name+'.partial')
 expected=digest(src)
 try:
  with open(src,'rb') as r, open(temp,'xb') as w:
   shutil.copyfileobj(r,w); w.flush(); os.fsync(w.fileno())
  if digest(temp)!=expected: raise OSError('Drive staging checksum mismatch: '+dst.name)
  os.replace(temp,dst)
  if digest(dst)!=expected: raise OSError('Drive final checksum mismatch: '+dst.name)
 finally:
  if temp.exists(): temp.unlink()
 return expected
def verify_clip(path):
 raw=subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-count_frames','-show_entries','stream=width,height,r_frame_rate,nb_read_frames','-of','json',str(path)],text=True,timeout=25)
 details=json.loads(raw)['streams'][0]
 if (details['width'],details['height'],details['r_frame_rate'],details['nb_read_frames'])!=(832,480,'16/1','49'):
  raise ValueError('Incorrect clip format: '+repr(details))
 return json.loads(raw)
def persist(local,remote,stage=None,pack=False):
 local,remote=Path(local),Path(remote)
 if stage:
  clip=local/(stage+'.mp4')
  verify_clip(clip)
  replace_verified(clip,remote/clip.name)
  (local/(stage+'_ffprobe.json')).write_text(json.dumps(verify_clip(remote/clip.name),indent=2))
  data=json.loads((local/'benchmark.json').read_text())
  if data['stages'][stage]['status']!='PASS': raise ValueError('Stage is not PASS')
  for required in (stage+'_telemetry.json',stage+'_events.json',stage+'_model_events.json',stage+'_ffmpeg.log','production_B_comfy.log'):
   if not (local/required).is_file(): raise FileNotFoundError(required)
 hashes={}
 for p in sorted(local.iterdir()):
  if p.is_file() and not p.name.endswith(('.tmp','.partial','.zip')) and p.name!='SHA256SUMS':
   hashes[p.name]=replace_verified(p,remote/p.name)
 (local/'SHA256SUMS').write_text(''.join(f'{sha}  {name}\n' for name,sha in hashes.items()))
 replace_verified(local/'SHA256SUMS',remote/'SHA256SUMS')
 if pack:
  zip_path=local/'AI-Serial-Colab-CP03B-R1.zip'
  with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED) as z:
   for n in [*hashes,'SHA256SUMS']: z.write(remote/n,n)
  with zipfile.ZipFile(zip_path) as z:
   if z.testzip() is not None: raise OSError('ZIP CRC mismatch')
  zip_digest=replace_verified(zip_path,remote/zip_path.name)
  (local/'ZIP.sha256').write_text(f'{zip_digest}  {zip_path.name}\n')
  replace_verified(local/'ZIP.sha256',remote/'ZIP.sha256')
 return hashes
