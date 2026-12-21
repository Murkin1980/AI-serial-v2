import json, pathlib, zlib, base64
root=pathlib.Path(__file__).resolve().parent
src=root/'baseline' if (root/'baseline').is_dir() else root.parent/'serial-kaggle-v3'
items={x:(src/x).read_text() for x in ('bootstrap_v1.py','benchmark_v2.py','run_v3.py','baseline_workflow.json')}
items['persist.py']=(root/'persist.py').read_text()
r=items['run_v3.py']
r=r.replace('import benchmark_v2 as b','import benchmark_v2 as b\nfrom persist import persist')
r=r.replace('b.END=b.T+52*60;', "b.END=b.T+min(52*60,float(os.environ['AI_SERIAL_REMAINING_S']));")
r=r.replace('O=b.O',"O=b.O\nREMOTE=Path(os.environ['AI_SERIAL_DRIVE_OUT'])\nb.R['platform']='Google Colab'\nb.R['gpu_session_cap_s']=3300")
r=r.replace(" if not 1<=len(g)<=2 or any('T4' not in x['name'] for x in g):"," if len(g)!=1 or any('T4' not in x['name'] for x in g):")
r=r.replace("    events.append({'t':b.used(),**x})","    events.append({'t':b.used(),**x})\n    if x['type']=='progress' and x['data'].get('node')=='8':b.log('SAMPLING '+str(x['data'].get('value'))+'/'+str(x['data'].get('max')))")
r=r.replace(' t=b.now(); start=b.used()', " t=b.now(); start=b.used(); b.log('COLAB_GENERATING '+name)")
r=r.replace("  b.R['comfy_startup_s']=s.startup; b.R['comfy_system_stats']=s.stats","  b.R['comfy_startup_s']=s.startup; b.R['comfy_system_stats']=s.stats\n  b.R['pre_generation_elapsed_s']=b.used();b.publish()")
r=r.replace("    if b.left()<940:","    if i>=2:\n     b.skip(name,'Optional third generation not authorized in R1');break\n    if b.left()<980:")
r=r.replace("    if not monitored(s,ws,ev,client,name,seed,change):break","    if not monitored(s,ws,ev,client,name,seed,change):break\n    persist(O,REMOTE,stage=name)\n    b.R['stages'][name]['drive_verified']=True;b.publish()\n    persist(O,REMOTE)\n    b.log('DRIVE_STAGE_VERIFIED '+name)")
r=r.replace(' b.publish()\n try:main()', ' b.publish();code=0\n try:main()')
r=r.replace("  b.R['fatal']=str(e);", "  code=1;b.R['fatal']=str(e);")
r=r.replace("  b.publish();b.log('V3_FINISHED')","  b.publish();b.log('V3_FINISHED')\n  if not b.R['stages']['B_cold'].get('drive_verified'): code=2\n  if b.R['stages']['B_warm_seed']['status']=='FAIL':code=3\n  try: persist(O,REMOTE)\n  except Exception as e: b.log('DRIVE_EXPORT_FAILED '+str(e));code=4\n sys.exit(code)")
items['run_v3.py']=r
for n,s in items.items():
 if n.endswith('.py'):compile(s,n,'exec')
(root/'sources').mkdir(exist_ok=True)
for n,s in items.items():(root/'sources'/n).write_text(s)
packed=base64.b64encode(zlib.compress(json.dumps(items).encode(),9)).decode()
mount=(root/'drive_probe.py').read_text()
gpu='''import time, subprocess, shutil
gpu_first_observed=time.monotonic()
gpu_result=subprocess.check_output(['nvidia-smi','--query-gpu=name,memory.total,driver_version','--format=csv,noheader'],text=True,timeout=10).strip()
assert len(gpu_result.splitlines())==1 and 'T4' in gpu_result, 'Exactly one T4 required'
assert shutil.which('ffmpeg') and shutil.which('ffprobe'), 'FFmpeg tools missing'
assert shutil.disk_usage('/content').free>=16*2**30,'Insufficient work disk'
print('GPU_PREFLIGHT_PASS',gpu_result,flush=True)
'''
run='''import base64,zlib,json,os,pathlib,signal,sys,subprocess,time,datetime,uuid,threading
assert globals().get('gpu_first_observed'), 'First run the cell that checks the GPU.'
assert globals().get('probe_digest') and os.path.ismount('/content/drive'), 'Mount and verify Drive in this same session first.'
assert hashlib.sha256(probe.read_bytes()).hexdigest()==probe_digest,'Drive probe readback mismatch'
assert not globals().get('cp_ran'), 'No reruns in this session'
cp_ran=True
# Upper guard starts at first GPU observation; launch immediately after allocating GPU.
deadline=gpu_first_observed+53*60
assert deadline-time.monotonic()>1000,'Insufficient remaining time'
local=pathlib.Path('/content/ai-serial-colab-r1')
local.mkdir(exist_ok=False)
remote=target/(datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'-'+uuid.uuid4().hex[:8])
remote.mkdir(exist_ok=False)
print('DRIVE_RUN_DIRECTORY',remote,flush=True)
packed=PACKED
for n,s in json.loads(zlib.decompress(base64.b64decode(packed))).items(): (local/n).write_text(s)
sys.path.insert(0,str(local))
from persist import persist
env=dict(os.environ,AI_SERIAL_OUT=str(local),AI_SERIAL_DRIVE_OUT=str(remote),PYTHONDONTWRITEBYTECODE='1',CUDA_VISIBLE_DEVICES='0')
rc=70
try:
    if not __import__('importlib').util.find_spec('websocket'):
        subprocess.run([sys.executable,'-m','pip','install','websocket-client==1.8.0'],check=True,timeout=45)
    env['AI_SERIAL_REMAINING_S']=str(max(1,deadline-time.monotonic()-25))
    p=subprocess.Popen([sys.executable,'-u',str(local/'run_v3.py')],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1,start_new_session=True)
    def stream():
        with (local/'console.log').open('w') as f:
            for line in p.stdout:
                print(line.rstrip(),flush=True);f.write(line);f.flush()
    reader=threading.Thread(target=stream,daemon=True);reader.start()
    try: rc=p.wait(timeout=max(1,deadline-time.monotonic()))
    except subprocess.TimeoutExpired:
        os.killpg(p.pid,signal.SIGKILL);p.wait();rc=124
    reader.join(timeout=3)
finally:
    meta={'runner_exit_code':rc,'gpu_observed_elapsed_s':round(time.monotonic()-gpu_first_observed,3),'kaggle_untouched':True,'colab_remaining_quota':None}
    (local/'run_status.json').write_text(json.dumps(meta,indent=2))
    persist(local,remote,pack=True)
    print('DRIVE_FINAL_VERIFIED',str(remote),meta,flush=True)
    print((local/'benchmark.json').read_text()[:15000] if (local/'benchmark.json').is_file() else 'BENCHMARK_UNAVAILABLE',flush=True)
if rc: raise RuntimeError('CP-03B-R1 runner exit '+str(rc))
'''.replace('PACKED',repr(packed))
cells=[]
for i,(kind,code) in enumerate([('markdown','# AI Serial • Colab CP-03B-R1\nUse the separate CPU probe first. For this run select a free T4, then execute cells 1–3 in order. Never select Run all after a restart. Do not rerun without explicit approval. Results are written immediately to a unique private MyDrive directory. Verify files in Drive before closing the runtime. No browser download is required.'),('code',gpu),('code',mount),('code',run)]):
 c=dict(cell_type=kind,id='r1-'+str(i),metadata={},source=code.splitlines(keepends=True))
 if kind=='code': compile(code,'cell'+str(i),'exec');c.update(execution_count=None,outputs=[])
 cells.append(c)
nb=dict(nbformat=4,nbformat_minor=5,metadata={'colab':{'provenance':[]},'accelerator':'GPU','kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}},cells=cells)
(root/'AI-Serial-Colab-CP03B-R1.ipynb').write_text(json.dumps(nb,ensure_ascii=False,indent=1))
