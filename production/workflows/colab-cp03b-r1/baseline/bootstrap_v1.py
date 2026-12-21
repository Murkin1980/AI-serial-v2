"""Kaggle AI Serial smoke test; synthetic inputs, no model/API billing."""
import os, time, sys, subprocess, json, shutil, pathlib, signal, traceback, urllib.request, threading
OUT=pathlib.Path(os.environ.get('AI_SERIAL_OUT','/kaggle/working/ai-serial-results'))
SRC=pathlib.Path('/tmp/ai-serial-kaggle')
OUT.mkdir(parents=True,exist_ok=True); SRC.mkdir(parents=True,exist_ok=True)
START=time.monotonic()
# 32 min per run; less than 64 device-min even on a dual GPU allocation.
DEADLINE=START+32*60
COMFY='d01a94788a03b30ee1772a764e438686dcdc0408'
WAN='d6258323e18f14c60d37899da97ca555f3118259'
FILES=['diffusion_models/wan2.1_t2v_1.3B_fp16.safetensors','text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors','vae/wan_2.1_vae.safetensors']
R={'budget_usd':0,'run_cap_seconds':1920,'comfy_commit':COMFY,'wan_revision':WAN,'phases':{}}
def save():
 R['elapsed_seconds']=round(time.monotonic()-START,3)
 (OUT/'results.json').write_text(json.dumps(R,indent=2,ensure_ascii=False,default=str))
def run(args, seconds=90, cwd=None, name='command'):
 left=int(DEADLINE-time.monotonic())
 if left<=1: raise TimeoutError('Global time cap')
 log=OUT/(name+'.log')
 with log.open('ab') as f:
  p=subprocess.Popen(list(map(str,args)),cwd=cwd,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
  try: code=p.wait(timeout=min(seconds,left))
  except subprocess.TimeoutExpired:
   os.killpg(p.pid,signal.SIGKILL); p.wait(); raise TimeoutError(name)
 if code: raise RuntimeError(f'{name} exit {code}; '+log.read_text(errors='replace')[-600:])
 return log.read_text(errors='replace')
def phase(name,fn):
 begin=time.monotonic()
 try:
  v=fn()
  R['phases'][name]={'status':'PASS','detail':v,'seconds':round(time.monotonic()-begin,2)}
 except Exception as e:
  R['phases'][name]={'status':'FAIL','error':str(e),'seconds':round(time.monotonic()-begin,2)}
 finally:
  save(); print(name,R['phases'][name],flush=True)
def system():
 n=run(['nvidia-smi','--query-gpu=index,name,memory.total,memory.free,driver_version','--format=csv,noheader,nounits'],name='nvidia')
 p={}
 for path in ['/kaggle/working','/kaggle/input','/tmp']:
  if pathlib.Path(path).exists():
   d=shutil.disk_usage(path); p[path]={'free_GiB':round(d.free/2**30,2),'total_GiB':round(d.total/2**30,2)}
 return {'gpu_index_name_total_VRAM_MiB_free_VRAM_MiB_driver':n.strip().splitlines(),'storage':p,'ram':open('/proc/meminfo').readline().strip(),'python':sys.version,'cpu_count':os.cpu_count()}
def torch_test():
 import torch
 torch.set_grad_enabled(False)
 assert torch.cuda.is_available(),'CUDA not available'
 assert torch.cuda.device_count()<=2, 'More than two devices allocated; stop'
 torch.manual_seed(7)
 p=torch.cuda.get_device_properties(0)
 a=torch.randn(4096,4096,device='cuda',dtype=torch.float16)
 b=torch.randn_like(a)
 for _ in range(3): c=a@b
 torch.cuda.synchronize(); start=time.monotonic()
 for _ in range(24): c=a@b
 torch.cuda.synchronize()
 t=(time.monotonic()-start)/24
 return {'torch':torch.__version__,'cuda':torch.version.cuda,'device':p.name,'visible_gpus':torch.cuda.device_count(),'gpu_capability':torch.cuda.get_device_capability(0),'VRAM_GiB':round(p.total_memory/2**30,2),'fp16_4096_matmul_ms':round(t*1000,3),'fp16_matmul_TFLOPS':round(2*4096**3/t/1e12,2),'finite':bool(torch.isfinite(c).all())}
def blender():
 binary=shutil.which('blender')
 if not binary:
  a=SRC/'blender-4.5.3-linux-x64.tar.xz'
  run(['curl','-fL','--retry','1','--max-time','280','-o',a,'https://download.blender.org/release/Blender4.5/blender-4.5.3-linux-x64.tar.xz'],295,name='blender_download')
  run(['tar','-xf',a,'-C',SRC],120,name='blender_unpack')
  binary=str(SRC/'blender-4.5.3-linux-x64/blender')
 ver=run([binary,'--version'],30,name='blender_version').splitlines()[0]
 s=time.monotonic()
 run([binary,'-b','-t','4','--python-exit-code','3','--python',OUT/'blender_smoke.py','--',OUT],140,name='blender_headless')
 png=OUT/'blender_frame.png'
 assert png.stat().st_size>100
 details=json.loads((OUT/'blender_metrics.json').read_text()); details.update({'version':ver,'wall_seconds':round(time.monotonic()-s,2)})
 return details
def ffmpeg():
 exe=shutil.which('ffmpeg')
 if not exe:
  run([sys.executable,'-m','pip','install','imageio-ffmpeg==0.6.0'],90,name='ffmpeg_pip')
  import imageio_ffmpeg
  exe=imageio_ffmpeg.get_ffmpeg_exe()
 ver=run([exe,'-version'],30,name='ffmpeg_version').splitlines()[0]
 x=time.monotonic()
 run([exe,'-hide_banner','-y','-f','lavfi','-i','testsrc2=size=320x192:rate=24','-t','1','-c:v','libx264','-pix_fmt','yuv420p','-threads','2',OUT/'ffmpeg_smoke.mp4'],30,name='ffmpeg_smoke')
 assert (OUT/'ffmpeg_smoke.mp4').stat().st_size>100
 return {'version':ver,'24_frames_320x192_seconds':round(time.monotonic()-x,3),'path':exe}
def comfy_install():
 d=SRC/'ComfyUI'; d.mkdir(exist_ok=True)
 pkg=SRC/'comfy.tar.gz'
 run(['curl','-fLsS','--max-time','80','-o',pkg,f'https://codeload.github.com/Comfy-Org/ComfyUI/tar.gz/{COMFY}'],90,name='comfy_download')
 run(['tar','-xzf',pkg,'-C',d,'--strip-components=1'],40,name='comfy_unpack')
 import importlib.metadata
 con=SRC/'keep-torch.txt'; con.write_text('\n'.join(f'{x}=={importlib.metadata.version(x)}' for x in ['torch','torchvision','torchaudio'] if installed(x))+'\n')
 run([sys.executable,'-m','pip','install','-r',d/'requirements.txt','-c',con,'--disable-pip-version-check'],250,name='comfy_install')
 run([sys.executable,d/'main.py','--help'],60,cwd=d,name='comfy_cli')
 return {'revision':COMFY,'torch_constraint':con.read_text()}
def installed(name):
 import importlib.metadata
 try: importlib.metadata.version(name); return True
 except importlib.metadata.PackageNotFoundError: return False
def req(path,body=None):
 from urllib.request import Request,urlopen
 data=None if body is None else json.dumps(body).encode()
 with urlopen(Request('http://127.0.0.1:8188'+path,data,headers={'Content-Type':'application/json'}),timeout=12) as r:
  return json.load(r)
def wan():
 import torch
 if not torch.cuda.is_available() or torch.cuda.get_device_properties(0).total_memory<10*2**30:
  raise RuntimeError('CUDA GPU with at least 10 GiB is required for this preset')
 if shutil.disk_usage(SRC).free<13*2**30: raise RuntimeError('Less than 13 GiB scratch space after installs')
 d=SRC/'ComfyUI'
 if not (d/'main.py').exists(): raise RuntimeError('ComfyUI not installed')
 for f in FILES:
  dst=d/'models'/f; dst.parent.mkdir(parents=True,exist_ok=True)
  run(['curl','-fLsS','--retry','1','--max-time','245','-o',dst,'https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/'+WAN+'/split_files/'+f],260,name='wan_'+dst.name)
 log=(OUT/'comfy_wan.log').open('wb')
 env=dict(os.environ,CUDA_VISIBLE_DEVICES='0')
 p=subprocess.Popen([sys.executable,str(d/'main.py'),'--listen','127.0.0.1','--port','8188','--disable-all-custom-nodes','--lowvram','--output-directory',str(OUT)],cwd=d,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
 stop=threading.Event()
 def sample():
  with (OUT/'wan_vram.csv').open('w') as f:
   f.write('elapsed_s,gpu_used_MiB\n')
   while not stop.is_set():
    try:
     x=subprocess.check_output(['nvidia-smi','-i','0','--query-gpu=memory.used','--format=csv,noheader,nounits'],text=True,timeout=3).strip()
     f.write(f'{time.monotonic()-START:.2f},{x}\n'); f.flush()
    except Exception: pass
    stop.wait(2)
 sampler=threading.Thread(target=sample,daemon=True)
 try:
  wait=min(DEADLINE,time.monotonic()+105)
  while time.monotonic()<wait:
   if p.poll() is not None: raise RuntimeError('ComfyUI exited; see comfy_wan.log')
   try: req('/system_stats'); break
   except Exception: time.sleep(2)
  else: raise TimeoutError('ComfyUI local startup')
  info=req('/object_info')
  wf=json.loads((OUT/'wan_workflow.json').read_text())
  missing=[n['class_type'] for n in wf.values() if n['class_type'] not in info]
  assert not missing,missing
  assert time.monotonic()+90<DEADLINE,'Not enough time for inference'
  start=time.monotonic(); sampler.start()
  task=req('/prompt',{'prompt':wf})['prompt_id']
  while time.monotonic()<min(DEADLINE-12,start+12*60):
   hs=req('/history/'+task)
   if task in hs:
    item=hs[task]
    (OUT/'wan_history.json').write_text(json.dumps(item,ensure_ascii=False,indent=2))
    assert item.get('status',{}).get('status_str')=='success','Wan inference error, see history'
    frames=sorted(OUT.glob('wan_smoke_*.png'))
    assert len(frames)==17,f'Expected 17 frames, got {len(frames)}'
    secs=round(time.monotonic()-start,2)
    ff=R['phases'].get('ffmpeg',{}).get('detail',{}).get('path')
    result={'frames':len(frames),'width':320,'height':192,'steps':4,'seconds':secs,'fps_preview':16,'seconds_per_frame':round(secs/len(frames),3),'model_bytes':{f:(d/'models'/f).stat().st_size for f in FILES}}
    if ff:
     try:
      run([ff,'-y','-framerate','16','-pattern_type','glob','-i',str(OUT/'wan_smoke_*.png'),'-c:v','libx264','-pix_fmt','yuv420p',OUT/'wan_smoke.mp4'],25,name='wan_video')
      result['video']='wan_smoke.mp4'
     except Exception as e: result['video_error']=str(e)
    return result
   time.sleep(4)
  raise TimeoutError('Wan inference deadline')
 finally:
  stop.set()
  if sampler.is_alive(): sampler.join(timeout=4)
  if p.poll() is None: os.killpg(p.pid,signal.SIGKILL)
  p.wait(); log.close()
if __name__=='__main__':
 save()
 phase('system',system)
 if R['phases']['system']['status']!='PASS':
  print('No GPU assigned; not continuing.',flush=True); sys.exit(0)
 n=len(R['phases']['system']['detail']['gpu_index_name_total_VRAM_MiB_free_VRAM_MiB_driver'])
 if n not in (1,2): raise SystemExit('GPU allocation out of scope')
 for name,fn in [('pytorch',torch_test),('ffmpeg',ffmpeg),('blender',blender),('comfyui',comfy_install)]: phase(name,fn)
 if R['phases']['comfyui']['status']==R['phases']['pytorch']['status']=='PASS': phase('wan',wan)
 else: R['phases']['wan']={'status':'NOT_RUN','reason':'CUDA or ComfyUI prerequisite failed'};save()
 print('AI_SERIAL_COMPLETE',flush=True)
