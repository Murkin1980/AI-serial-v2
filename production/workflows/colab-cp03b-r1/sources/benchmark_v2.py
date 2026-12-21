"""Bounded, synthetic CP02/03; no paid APIs or automatic retries of tests."""
import os, time, sys, re, csv, copy, json, ast, shutil, signal, subprocess, threading, pathlib, gc, traceback
from concurrent.futures import ThreadPoolExecutor
import psutil
import bootstrap_v1 as boot
O=boot.OUT; D=boot.SRC/'ComfyUI'
T=time.monotonic(); END=T+48*60; boot.DEADLINE=END
R={'schema':2,'gpu_wall_cap_s':2880,'fps':16,'policy':{'budget_usd':0,'no_auto_retries':True,'gpu_before_ui':'00:06 / 30 hrs'},'bootstrap':{},'stages':{}}
PROFILES={'base':(320,192,17,4),'A':(512,288,33,12),'B':(832,480,49,20),'C':(832,480,81,25)}
LOCK=threading.Lock(); DEV={'0':15360,'1':15360}; STACKS={}; FFMPEG=None; BLENDER=None
def now(): return time.monotonic()
def used(): return round(now()-T,3)
def left(): return END-now()
def publish():
 with LOCK:
  R['elapsed_s']=used()
  p=O/'benchmark.tmp';p.write_text(json.dumps(R,indent=2,ensure_ascii=False));p.replace(O/'benchmark.json')
def log(s): print(s,flush=True)
def run(args,name,sec=180,env=None,cwd=None):
 if left()<5: raise TimeoutError('global deadline')
 with (O/(name+'.log')).open('wb') as f:
  p=subprocess.Popen(list(map(str,args)),cwd=cwd,env=env,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
  try: n=p.wait(timeout=max(1,min(sec,left()-2)))
  except subprocess.TimeoutExpired:
   kill(p); raise TimeoutError(name+' timeout')
 if n:
  msg=(O/(name+'.log')).read_text(errors='replace')[-2000:]
  raise RuntimeError(name+' exit '+str(n)+' '+msg)
def kill(p):
 if p and p.poll() is None:
  try: os.killpg(p.pid,signal.SIGKILL)
  except ProcessLookupError: pass
  p.wait(timeout=8)
def row():
 a=subprocess.check_output(['nvidia-smi','--query-gpu=index,name,memory.total,memory.used,utilization.gpu','--format=csv,noheader,nounits'],text=True,timeout=5)
 return [{'index':int(x[0]),'name':x[1].strip(),'total_mib':int(x[2]),'used_mib':int(x[3]),'util_pct':int(x[4])} for x in csv.reader(a.splitlines())]
class Monitor:
 def __init__(self,name):
  self.name=name;self.samples=[];self.stop=threading.Event();self.th=threading.Thread(target=self.sample,daemon=True)
 def sample(self):
  psutil.cpu_percent(None)
  while not self.stop.is_set():
   try:
    ram=psutil.virtual_memory()
    self.samples.append({'elapsed_s':used(),'cpu_pct':psutil.cpu_percent(None),'ram_used_mib':round(ram.used/2**20,2),'ram_available_mib':round(ram.available/2**20,2),'scratch_free_mib':round(shutil.disk_usage(boot.SRC).free/2**20),'output_free_mib':round(shutil.disk_usage(O).free/2**20),'gpus':row()})
   except Exception: pass
   self.stop.wait(1.0)
 def __enter__(self):
  self.th.start();return self
 def __exit__(self,*_):
  self.stop.set();self.th.join(timeout=7)
  (O/(self.name+'_telemetry.json')).write_text(json.dumps(self.samples))
 def summary(self,lower=None,upper=None):
  s=[x for x in self.samples if (lower is None or x['elapsed_s']>=lower) and (upper is None or x['elapsed_s']<=upper)]
  if not s:return {}
  avg=lambda a:round(sum(a)/len(a),2)
  return {'samples':len(s),'peak_VRAM_MiB_by_gpu':{str(i):max(g['used_mib'] for x in s for g in x['gpus'] if g['index']==i) for i in sorted({g["index"] for x in s for g in x["gpus"]})},'mean_GPU_util_pct_by_gpu':{str(i):avg([g['util_pct'] for x in s for g in x['gpus'] if g['index']==i]) for i in sorted({g["index"] for x in s for g in x["gpus"]})},'peak_RAM_used_MiB':max(x['ram_used_mib'] for x in s),'min_RAM_available_MiB':min(x['ram_available_mib'] for x in s),'mean_CPU_pct':avg([x['cpu_pct'] for x in s]),'scratch_free_MiB_first_last':[s[0]['scratch_free_mib'],s[-1]['scratch_free_mib']],'output_free_MiB_first_last':[s[0]['output_free_mib'],s[-1]['output_free_mib']]}
def perform(name,fn):
 t=now(); m=Monitor(name)
 try:
  with m: detail=fn()
  out={'status':'PASS','detail':detail}
 except Exception as e:
  out={'status':'FAIL','error':str(e),'trace':traceback.format_exc()[-4400:]}
 out.update({'wall_s':round(now()-t,3),'telemetry':m.summary()})
 if name in PROFILES and out['status']=='PASS':
  for r in [out['detail']['cold'],out['detail']['warm']]:
   r['telemetry']=m.summary(r['start_s'],r['end_s'])
 R['stages'][name]=out; publish()
 log(f'CP_STAGE {name} {out["status"]} {out["wall_s"]}s '+json.dumps(out.get('detail',out.get('error')),ensure_ascii=False)[:2100])
 return out
def boot_phase(name,fn):
 t=now()
 try:r={'status':'PASS','detail':fn()}
 except Exception as e:r={'status':'FAIL','error':str(e)}
 r['wall_s']=round(now()-t,3);R['bootstrap'][name]=r; publish()
 log('CP_BOOT '+name+' '+json.dumps(r,ensure_ascii=False)[:1500]);return r
def ff():
 global FFMPEG
 FFMPEG=shutil.which('ffmpeg')
 if not FFMPEG:
  run([sys.executable,'-m','pip','install','imageio-ffmpeg==0.6.0'],'ffmpeg-install',80)
  import imageio_ffmpeg
  FFMPEG=imageio_ffmpeg.get_ffmpeg_exe()
 run([FFMPEG,'-version'],'ffmpeg-version',15); return FFMPEG
def blender_setup():
 global BLENDER
 BLENDER=shutil.which('blender')
 if not BLENDER:
  a=boot.SRC/'blender-v2.tar.xz'
  run(['curl','-fLsS','--max-time','180','-o',a,'https://download.blender.org/release/Blender4.5/blender-4.5.3-linux-x64.tar.xz'],'blender-fetch',185)
  run(['tar','-xf',a,'-C',boot.SRC],'blender-unpack-v2',105)
  BLENDER=str(boot.SRC/'blender-4.5.3-linux-x64/blender')
 run([BLENDER,'--version'],'blender-version-v2',20);return BLENDER
def weights():
 total=now(); outcomes=[]
 for f in boot.FILES:
  dest=D/'models'/f; dest.parent.mkdir(parents=True,exist_ok=True);t=now()
  p=dest.with_suffix('.partial')
  run(['curl','-fLsS','--max-time','430','-o',p,'https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged/resolve/'+boot.WAN+'/split_files/'+f],'fetch_'+dest.stem,435)
  if p.stat().st_size<10_000_000: raise ValueError('Invalid size '+f)
  p.replace(dest); outcomes.append({'file':f,'bytes':dest.stat().st_size,'download_s':round(now()-t,3)})
  R['weight_progress']=outcomes.copy();publish()
 return {'total_download_s':round(now()-total,3),'files':outcomes}
def env_for(idx):
 return dict(os.environ,CUDA_VISIBLE_DEVICES=str(idx),OMP_NUM_THREADS='2',MKL_NUM_THREADS='2',OPENBLAS_NUM_THREADS='2',PYTHONUNBUFFERED='1')
def req(port,path,body=None):
 from urllib.request import Request,urlopen
 data=json.dumps(body).encode() if body is not None else None
 with urlopen(Request('http://127.0.0.1:'+str(port)+path,data,headers={'Content-Type':'application/json'}),timeout=8) as f:return json.load(f)
class Server:
 def __init__(self,name,gpu):
  self.name=name;self.gpu=gpu;self.port=8188+gpu;self.p=None;self.lines=[];self.work=O/('work_'+name);self.work.mkdir(exist_ok=True)
 def reader(self):
  with (O/(self.name+'_comfy.log')).open('w') as f:
   for line in self.p.stdout:
    l=re.sub(r'\x1b\[[0-9;]*m','',line).strip()
    if not l:continue
    entry=(used(),l);self.lines.append(entry);f.write(f'{entry[0]:.3f} {l}\n');f.flush()
 def __enter__(self):
  t=now()
  args=[sys.executable,str(D/'main.py'),'--listen','127.0.0.1','--port',str(self.port),'--disable-all-custom-nodes','--lowvram','--output-directory',str(self.work)]
  self.p=subprocess.Popen(args,cwd=D,env=env_for(self.gpu),stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1,start_new_session=True)
  self.thread=threading.Thread(target=self.reader,daemon=True);self.thread.start()
  try:
   while now()<min(t+100,END-3):
    if self.p.poll() is not None:raise RuntimeError(f'ComfyUI exited {self.p.returncode}: '+str(self.lines[-8:]))
    try:
     self.stats=req(self.port,'/system_stats');self.startup=round(now()-t,3);return self
    except Exception:time.sleep(1)
   raise TimeoutError('ComfyUI startup')
  except Exception:kill(self.p);raise
 def __exit__(self,*_):
  kill(self.p);self.thread.join(timeout=4)
 def inference(self,run_name,profile,seed,seconds,cold):
  w,h,n,steps=PROFILES[profile]
  graph=json.loads((O/'baseline_workflow.json').read_text())
  graph['6']['inputs'].update(width=w,height=h,length=n)
  graph['8']['inputs'].update(seed=seed,steps=steps)
  graph['10']['inputs']['filename_prefix']=run_name
  (O/(run_name+'_workflow.json')).write_text(json.dumps(graph,indent=2))
  start=now(); start_s=used()
  ident=req(self.port,'/prompt',{'prompt':graph})['prompt_id']
  while now()<min(start+seconds,END-10):
   try:item=req(self.port,'/history/'+ident).get(ident)
   except Exception:
    if self.p.poll() is not None:raise RuntimeError('Server exited: '+str(self.lines[-10:]))
    time.sleep(1);continue
   if not item:time.sleep(1);continue
   stop=now(); stop_s=used()
   (O/(run_name+'_history.json')).write_text(json.dumps(item))
   st=item.get('status',{})
   if st.get('status_str')!='success':
    info=json.dumps(st); oom=bool(re.search(r'out.of.memory|OutOfMemory|OOM',info,re.I))
    raise RuntimeError(('OOM ' if oom else 'Inference failed ')+info[-1700:])
   frames=sorted(self.work.glob(run_name+'_*.png'))
   if len(frames)!=n:raise RuntimeError(f'{len(frames)} frames, expected {n}')
   target=O/(run_name+'.mp4')
   run([FFMPEG,'-y','-framerate','16','-pattern_type','glob','-i',str(self.work/(run_name+'_*.png')),'-c:v','libx264','-pix_fmt','yuv420p','-threads','2',target],run_name+'_encode',35)
   for frame in frames:frame.unlink()
   ev=[{'t_s_from_submit':round(ts-start_s,3),'event':line} for ts,line in self.lines if start_s<=ts<=stop_s and re.search(r'Requested to load|loaded complete|Staged|Initialization complete|Prompt executed',line,re.I)]
   milestones={}
   first={}
   for x in ev:
    line=x['event']; t=x['t_s_from_submit']
    if 'Requested to load' in line:
     first.setdefault('active',(line.split('Requested to load')[-1].strip(),t))
    if 'Staged' in line or 'loaded complete' in line:
     pair=first.pop('active',None)
     if pair:milestones[pair[0]]=round(t-pair[1],3)
   return {'gpu_physical_index':self.gpu,'cuda_visible_devices':str(self.gpu),'profile':profile,'seed':seed,'cold':cold,'width':w,'height':h,'frames':n,'steps':steps,'fps':16,'clip_s':n/16,'inference_wall_s':round(stop-start,3),'wall_s_per_video_s':round((stop-start)*16/n,3),'server_startup_s':self.startup,'start_s':start_s,'end_s':stop_s,'model_stage_log_deltas_s':milestones,'model_events':ev,'mp4':target.name}
  raise TimeoutError(f'{run_name} inference timed out')
def isolated(name,gpu,seed,seconds=430):
 with Server(name,gpu) as s:return s.inference(name,'base',seed,seconds,True)
def run_mix_blender():
 d=O/'work_mix_blender';d.mkdir(exist_ok=True); a=used()
 run([BLENDER,'-b','-t','2','--python-exit-code','3','--python',O/'blender_smoke.py','--',d],'mixed_blender',130,env_for(0))
 b=used()
 x=json.loads((d/'blender_metrics.json').read_text())
 if x['mode']!='CUDA': raise RuntimeError('Blender did not run in CUDA: '+x['mode'])
 shutil.copy(d/'blender_frame.png',O/'mixed_blender.png');shutil.rmtree(d)
 return dict(x,gpu_physical_index=0,cuda_visible_devices='0',start_s=a,end_s=b)
def mix():
 # Start Blender only after Wan is submitted, not just while its server starts.
 started=threading.Event()
 with Server('mixed_wan',1) as s:
  orig=req
  def tap(port,path,body=None):
   value=orig(port,path,body)
   if port==s.port and path=='/prompt':started.set()
   return value
  global_req=globals()['req'];globals()['req']=tap
  try:
   with ThreadPoolExecutor(max_workers=2) as ex:
    wa=ex.submit(s.inference,'mixed_wan','base',911,470,True)
    if not started.wait(timeout=max(1,min(35,left()-20))):raise TimeoutError('Wan not submitted before Blender')
    bl=ex.submit(run_mix_blender); w=wa.result();b=bl.result()
  finally:globals()['req']=global_req
 overlap=round(max(0,min(w['end_s'],b['end_s'])-max(w['start_s'],b['start_s'])),3)
 if overlap<=0: raise RuntimeError('The measured execution intervals did not overlap')
 return {'wan':w,'blender':b,'overlap_s':overlap}
def profile(name,secs):
 with Server('production_'+name,0) as s:
  cold=s.inference(name+'_cold',name,400,secs,True)
  # Different seed forces a new denoising pass. Text conditioning/model caching is allowed.
  warm=s.inference(name+'_warm',name,401,secs,False)
 return {'cold':cold,'warm':warm}
def skip(name,reason):
 R['stages'][name]={'status':'NOT_RUN','reason':reason}; publish();log('CP_SKIP '+name+' '+reason)
def main():
 R['system']={'gpus':row(),'ram_total_mib':round(psutil.virtual_memory().total/2**20,2),'cpu_count':os.cpu_count(),'output_free_mib':round(shutil.disk_usage(O).free/2**20),'scratch_free_mib':round(shutil.disk_usage(boot.SRC).free/2**20),'python':sys.version}
 publish();log('CP_SYSTEM '+json.dumps(R['system']))
 if len(R['system']['gpus'])!=2 or any('T4' not in x['name'] for x in R['system']['gpus']):raise RuntimeError('Expected exactly two T4; stopped')
 for name,fn in [('pytorch',boot.torch_test),('ffmpeg',ff),('comfyui',boot.comfy_install),('weights',weights)]:
  if boot_phase(name,fn)['status']!='PASS':raise RuntimeError('Prerequisite failed: '+name)
 b=boot_phase('blender',blender_setup)['status']=='PASS'
 a0=perform('single_seed_42',lambda:isolated('single_42',0,42))
 a1=perform('single_seed_43',lambda:isolated('single_43',0,43)) if a0['status']=='PASS' and left()>210 else None
 if a1 is None:skip('single_seed_43','First baseline failed or insufficient time')
 def dual():
  with ThreadPoolExecutor(max_workers=2) as e:
   fs=[e.submit(isolated,'dual_gpu0_42',0,42),e.submit(isolated,'dual_gpu1_43',1,43)]
   result=[]
   for f in fs:
    try:result.append(f.result())
    except Exception as err:result.append({'error':str(err)})
   if any('error' in q for q in result):
    R['partial_dual']=result;publish()
    raise RuntimeError(str([q.get('error') for q in result]))
   return result
 if a1 and a1['status']=='PASS' and left()>240 and psutil.virtual_memory().available>14*2**30:
  dualr=perform('dual',dual)
  if dualr['status']=='PASS':
   pair=dualr['detail']; single=[a0['detail'],a1['detail']]
   serial=sum(x['inference_wall_s'] for x in single)
   concurrent=max(x['end_s'] for x in pair)-min(x['start_s'] for x in pair)
   R['dual_speedup']={'serial_inference_sum_s':round(serial,3),'parallel_inference_window_s':round(concurrent,3),'inference_2clip_speedup':round(serial/concurrent,3),'full_pair_speedup':round((a0['wall_s']+a1['wall_s'])/dualr['wall_s'],3)};publish()
 else:skip('dual','Time/RAM gate or baseline not passed')
 if b and a0['status']=='PASS' and left()>290:perform('mixed_blender_wan',mix)
 else:skip('mixed_blender_wan','Blender, Wan baseline or time gate not passed')
 prior=None
 for name,gate,secs in [('A',360,430),('B',430,525),('C',590,620)]:
  g=row()[0]
  if prior is not None and prior['status']!='PASS':skip(name,'Previous production stage failed; no automatic retries');continue
  required=gate
  if prior and prior['status']=='PASS':
   previous=prior['detail']; required=max(gate,130+1.55*(previous['cold']['inference_wall_s']+previous['warm']['inference_wall_s']))
  if a0['status']!='PASS' or left()<required or psutil.virtual_memory().available<9*2**30 or (g['total_mib']-g['used_mib'])<10000:
   skip(name,f'Preflight: {left():.0f}s left, require {required:.0f}s, GPU free {g["total_mib"]-g["used_mib"]} MiB, RAM {psutil.virtual_memory().available/2**30:.1f} GiB');prior={'status':'NOT_RUN'};continue
  prior=perform(name,lambda:profile(name,secs))
if __name__=='__main__':
 publish()
 try:main()
 except Exception as e:R['fatal']=str(e);log('CP_FATAL '+str(e))
 finally:
  for k in ['single_seed_42','single_seed_43','dual','mixed_blender_wan','A','B','C']:
   if k not in R['stages']:skip(k,'Prerequisites failed or time budget exhausted')
  publish();log('CP_V2_FINISHED')
