"""One bounded CP-03B benchmark using v2 backend and graph config."""
import os, sys, re, json, uuid, threading, time, shutil, traceback
import psutil
import benchmark_v2 as b
from persist import persist
from pathlib import Path

b.END=b.T+min(52*60,float(os.environ['AI_SERIAL_REMAINING_S'])); b.boot.DEADLINE=b.END
b.PROFILES={'B':(832,480,49,20)}
b.R={'schema':3,'phase':'CP-03B','gpu_wall_cap_s':3120,'timeout_per_generation_s':900,'policy':{'budget_usd':0,'no_auto_retries':True,'physical_gpu_used':0,'no_profile_C':True},'bootstrap':{},'stages':{}}
O=b.O
REMOTE=Path(os.environ['AI_SERIAL_DRIVE_OUT'])
b.R['platform']='Google Colab'
b.R['gpu_session_cap_s']=3300
NODES={'4':'text_positive','5':'text_negative','8':'sampler','9':'vae_decode','10':'png_save'}
NEW='A single blue sphere rolls slowly across a matte gray studio floor. Fixed camera, soft studio light, smooth motion, clean backdrop.'

def observe(ws, events, stop):
 import websocket
 while not stop.is_set():
  try:raw=ws.recv()
  except websocket.WebSocketTimeoutException:continue
  except Exception as e:
   if not stop.is_set():events.append({'t':b.used(),'type':'observer_error','data':str(e)})
   break
  if not raw or not isinstance(raw,str):continue
  try:
   x=json.loads(raw)
   if x['type'] in ('execution_start','execution_cached','executing','progress','execution_success','execution_error'):
    events.append({'t':b.used(),**x})
    if x['type']=='progress' and x['data'].get('node')=='8':b.log('SAMPLING '+str(x['data'].get('value'))+'/'+str(x['data'].get('max')))
  except (KeyError,ValueError):pass

def metrics(events, ident):
 E=[x for x in events if isinstance(x['data'],dict) and x['data'].get('prompt_id')==ident]
 starts=[(x['t'],str(x['data'].get('node'))) for x in E if x['type']=='executing']
 cached={str(n) for x in E if x['type']=='execution_cached' for n in x['data'].get('nodes',[])}
 phases={}
 for n,name in NODES.items():
  if n in cached:phases[name]={'status':'cached','s':0.0};continue
  for (t,k),(end,_) in zip(starts,starts[1:]):
   if k==n:
    phases[name]={'status':'timed','s':round(end-t,3),'start_s':t,'end_s':end};break
  if name not in phases:phases[name]={'status':'unobserved','s':None}
 parts=[phases[k]['s'] for k in ('text_positive','text_negative')]
 phases['text_total_s']=round(sum(parts),3) if all(x is not None for x in parts) else None
 return phases,E

def one(s, ws, events, client, name, seed, change_text):
 graph=json.loads((O/'baseline_workflow.json').read_text())
 graph['6']['inputs'].update(width=832,height=480,length=49)
 graph['8']['inputs'].update(seed=seed,steps=20)
 if change_text:graph['4']['inputs']['text']=NEW
 graph['10']['inputs']['filename_prefix']=name
 (O/(name+'_workflow.json')).write_text(json.dumps(graph,indent=2))
 t=b.now(); start=b.used(); b.log('COLAB_GENERATING '+name)
 ident=b.req(s.port,'/prompt',{'prompt':graph,'client_id':client})['prompt_id']
 try:
  while b.now()<min(t+900,b.END-12):
   try:item=b.req(s.port,'/history/'+ident).get(ident)
   except Exception:
    if s.p.poll() is not None:raise RuntimeError('ComfyUI exited')
    time.sleep(1);continue
   if not item:time.sleep(1);continue
   end=b.used()
   (O/(name+'_history.json')).write_text(json.dumps(item))
   if item.get('status',{}).get('status_str')!='success':raise RuntimeError(json.dumps(item.get('status',{}))[-2400:])
   frames=sorted(s.work.glob(name+'_*.png'))
   if len(frames)!=49:raise RuntimeError(f'Expected 49 frames, got {len(frames)}')
   mark=b.now()
   b.run([b.FFMPEG,'-y','-framerate','16','-pattern_type','glob','-i',str(s.work/(name+'_*.png')),'-c:v','libx264','-pix_fmt','yuv420p','-threads','2',O/(name+'.mp4')],name+'_ffmpeg',60)
   ff=round(b.now()-mark,3)
   for frame in frames:frame.unlink()
   phases,_=metrics(events,ident)
   return {'seed':seed,'prompt_changed':change_text,'frames':49,'fps':16,'width':832,'height':480,'steps':20,'clip_s':49/16,'seconds_per_video_second':round((end-start)/(49/16),3),'start_s':start,'end_s':end,'inference_s':round(end-start,3),'ffmpeg_s':ff,'phases':phases,'mp4':name+'.mp4'}
  raise TimeoutError('generation exceeded 900 s or session guard')
 finally:
  _,es=metrics(events,ident)
  (O/(name+'_events.json')).write_text(json.dumps(es))
  (O/(name+'_model_events.json')).write_text(json.dumps([x for x in s.lines if x[0]>=start and re.search(r'load|offload|initializ|device|Prompt executed',x[1],re.I)],indent=2))

def monitored(s,ws,ev,client,name,seed,change):
 m=b.Monitor(name)
 try:
  with m:r={'status':'PASS','detail':one(s,ws,ev,client,name,seed,change)}
 except Exception as e:r={'status':'FAIL','error':str(e),'trace':traceback.format_exc()[-4400:]}; 
 r['telemetry']=m.summary()
 for value in r.get('detail',{}).get('phases',{}).values():
  if isinstance(value,dict) and 'start_s' in value:value['telemetry']=m.summary(value['start_s'],value['end_s'])
 b.R['stages'][name]=r;b.publish()
 b.log('V3_STAGE '+name+' '+r['status']+' '+json.dumps(r.get('detail',r.get('error')),ensure_ascii=False)[:2100])
 return r['status']=='PASS'

def main():
 import websocket
 g=b.row()
 if len(g)!=1 or any('T4' not in x['name'] for x in g):raise RuntimeError('Only 1 or 2 allocated Tesla T4 accepted; fail closed.')
 b.R['system']={'allocated_gpus':g,'visible_for_comfy':'0','cpu_count':os.cpu_count(),'total_ram_mib':round(psutil.virtual_memory().total/2**20),'output_free_mib':round(shutil.disk_usage(O).free/2**20)}
 b.publish();b.log('V3_SYSTEM '+json.dumps(b.R['system']))
 for name,fn in [('pytorch',b.boot.torch_test),('ffmpeg',b.ff),('comfyui',b.boot.comfy_install),('weights',b.weights)]:
  if b.boot_phase(name,fn)['status']!='PASS':raise RuntimeError('Prerequisite failed: '+name)
 with b.Server('production_B',0) as s:
  b.R['comfy_startup_s']=s.startup; b.R['comfy_system_stats']=s.stats
  b.R['pre_generation_elapsed_s']=b.used();b.publish()
  client=uuid.uuid4().hex
  ws=websocket.create_connection(f'ws://127.0.0.1:{s.port}/ws?clientId={client}',timeout=6,suppress_origin=True)
  ws.settimeout(1)
  ev=[]; stop=threading.Event()
  thread=threading.Thread(target=observe,args=(ws,ev,stop),daemon=True);thread.start()
  try:
   for i,(name,seed,change) in enumerate([('B_cold',400,False),('B_warm_seed',401,False),('B_warm_prompt',402,True)]):
    if i>=2:
     b.skip(name,'Optional third generation not authorized in R1');break
    if b.left()<980:
     b.skip(name,f'Only {b.left():.0f}s remaining; 940s guard');break
    if not monitored(s,ws,ev,client,name,seed,change):break
    persist(O,REMOTE,stage=name)
    b.R['stages'][name]['drive_verified']=True;b.publish()
    persist(O,REMOTE)
    b.log('DRIVE_STAGE_VERIFIED '+name)
  finally:
   stop.set();ws.close();thread.join(timeout=4)
   (O/'socket_health.json').write_text(json.dumps({'event_count':len(ev),'observer_errors':[e for e in ev if e['type']=='observer_error']}))
 
if __name__=='__main__':
 b.publish();code=0
 try:main()
 except Exception as e:
  code=1;b.R['fatal']=str(e);b.log('V3_FATAL '+str(e));(O/'fatal.log').write_text(traceback.format_exc())
 finally:
  for name in ('B_cold','B_warm_seed','B_warm_prompt'):
   if name not in b.R['stages']:b.skip(name,'Previous stage failed or insufficient time; no retry')
  b.publish();b.log('V3_FINISHED')
  if not b.R['stages']['B_cold'].get('drive_verified'): code=2
  if b.R['stages']['B_warm_seed']['status']=='FAIL':code=3
  try: persist(O,REMOTE)
  except Exception as e: b.log('DRIVE_EXPORT_FAILED '+str(e));code=4
 sys.exit(code)
