"""Cross-check saved bytes, geometric witnesses and rig outputs. No bpy."""
from pathlib import Path
import json,math,sys,hashlib
p=Path(__file__).resolve().parents[1]
read=lambda f:json.loads((p/f).read_text())
sys.path.insert(0,str(p/'inputs'))
from motion_library import sequence_frames,MOTION_NAMES
archive=read('ARTIFACT_INVENTORY.json')
raw=archive['CP-CHAR-01-MAIN-FILES.zip']['raw_curves']
observed=read('evidence/observed.json')
assert all(raw[k]==observed[k]['curves'] for k in raw)
print('Raw and Blender selected FCurve lists agree',len(raw),'files, non-empty',sum(bool(x) for x in raw.values()))
heads=read('evidence/heads.json')
for f in (p/'inputs').glob('*.py'):
    b=f.read_bytes()
    h=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
    assert any(x['sha']==h and x['path'].endswith('/'+f.name) for x in heads['characterTree']+heads['motionTree'])
    print(f.name,h)
def minus(a,b):return [x-y for x,y in zip(a,b)]
def cross(a,b):return [a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def intersects(o,end,a,b,c):
    # Moller-Trumbore, open segment and barycentric interior
    d=minus(end,o);e=minus(b,a);f=minus(c,a);h=cross(d,f);det=dot(e,h)
    if abs(det)<1e-18:return False
    s=minus(o,a);u=dot(s,h)/det;q=cross(s,e);v=dot(d,q)/det;t=dot(f,q)/det
    return min(u,v,1-u-v,t,1-t)>1e-8
for frame,s in read('evidence/surface.json')['frames'].items():
    for x in s['witness']:
        vs=x['vertices']
        assert any(intersects(vs[i][j],vs[i][(j+1)%3],*vs[1-i]) for i in (0,1) for j in range(3))
        print('strict lip-weighted witness',frame,x['ids'],x['labels'])
poses=next(v['root_samples'] for v in archive.values() if 'root_samples' in v)
get=lambda n:poses['rig-demo-001/poses/pose_%06d.json'%n][2]
track=sequence_frames([dict(name=m,duration=.7,amplitude=.9) for m in MOTION_NAMES],16)
for n in (44,55):
    requested=track[n-1]['pose']['bones']['root'][2]
    actual=get(n)['root']['rotation_euler'][2]
    assert abs(actual-requested)>.12
    print('turn',n,requested,actual,get(n)['root']['world'])
for n in [12,17,22,23,28,33]:
    foot=get(n)['foot.L']['world']
    print('foot.L head',n,foot,'inside platform box',abs(foot[0])<2.5 and abs(foot[1])<1.8 and -.92<foot[2]<-.68)
