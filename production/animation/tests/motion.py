"""Read-only independent characterization; no Blender import."""
from pathlib import Path
import json,sys,math,hashlib
p=Path(__file__).resolve().parents[1]/'inputs'
b=(p/'motion_library.py').read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=='4f43d49f21ba8481e981cbf11e1094a1b981623d'
sys.path.insert(0,str(p))
from motion_library import pose_for_motion as f,sequence_frames,MOTION_NAMES
out={}
for m in MOTION_NAMES:
    samples=[f(m,i/100) for i in range(101)]
    equal=all(s==f(m,i/100,direction=90) for i,s in enumerate(samples))
    assert equal
    out[m]=dict(direction_0_equals_90=equal,root_xyz=[s['root_translation'] for s in samples[::25]],root_euler=[s['bones']['root'] for s in samples[::25]],thigh=[s['bones']['thigh.L'][0] for s in samples[::25]])
    if m in ('walk','run'):
        assert all(s['root_translation']==[0,0,0] for s in samples)
        assert all(s['bones']['foot.L']==s['bones']['foot.R']==[0,0,0] for s in samples)
    if m.startswith('turn_'):
        v=samples[-1]['root_translation'][2]
        assert v==samples[-1]['bones']['root'][2] and math.isclose(abs(v),math.radians(70))
    if m in ('sit_down','stand_up'):
        a,b,c=out[m]['thigh'][::2]
        assert abs(a-c)<1e-8 and abs(a-b)>.9
for key in ('speed','transition'):
    def track(k):return sequence_frames([dict(name='walk',duration=1,**{key:k}),dict(name='run')],16)
    out[key+'_ignored']=track(.1)==track(.9)
    assert out[key+'_ignored']
print(json.dumps(out,indent=2))
