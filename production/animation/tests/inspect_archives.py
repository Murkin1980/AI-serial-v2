"""Reads supplied ZIPs only. Usage: python tests/inspect_archives.py <directory>"""
import sys,json,hashlib,zipfile,struct
from pathlib import Path,PurePosixPath
root=Path(sys.argv[1])
report={}
sha=lambda b:hashlib.sha256(b).hexdigest()
def saved(b):
    # Targeted second reading of Blender v405 LE64 blocks only, fail on unexpected layout
    assert b[:12]==b'BLENDER-v405'
    blocks={};p=12
    while p<len(b):
        c,l,a,t,n=struct.unpack_from('<4siQii',b,p);p+=24
        blocks[a]=(t,n,b[p:p+l]);p+=l
    out={}
    for t,n,d in blocks.values():
        if t!=52 or len(d)!=120:continue
        paths=[blocks[x][2] for x in struct.unpack('<15Q',d) if x in blocks and blocks[x][2].startswith((b'key_blocks[',b'pose.bones["jaw_master"].rotation'))]
        if not paths:continue
        path=paths[0].split(b'\0')[0].decode()
        if not any(x in path for x in ('jawOpen','Smile','jaw_master')):continue
        pts=[blocks[x] for x in struct.unpack('<15Q',d) if x in blocks and blocks[x][0]==152]
        if len(pts)!=1:continue
        _,count,data=pts[0];assert len(data)==count*72
        out[path+':'+str(struct.unpack_from('<i',d,84)[0])]=list(struct.iter_unpack('<12xff52x',data))
    return out
for pat in ['CP-CHAR-01-MAIN-FILES.zip','CP-ANIM-RESEARCH-01.zip','blender-director-cp5*.zip','blender-director-local*.zip','AI-Serial-Kaggle-v3-Interim.zip']:
    f=next(root.glob(pat))
    with zipfile.ZipFile(f) as z:
        assert z.testzip()==None
        a=report[f.name]={'sha256':sha(f.read_bytes()),'crc':'VERIFIED','entries':len(z.namelist()),'files':{},'checks':{}}
        for name in z.namelist():
            if name.endswith('/') or '/frames/' in name or '/poses/' in name or '/camera_projection/' in name:continue
            raw=z.read(name)
            a['files'][name]=sha(raw)
            if name.endswith('.blend') and pat.startswith('CP-CHAR'):
                a.setdefault('raw_curves',{})[name]=saved(raw)
            if name.lower().endswith('manifest.json'):
                m=json.loads(raw.decode('utf-8-sig'))
                rows=m.get('files',[]) or [e for frame in (m['frames'].values() if isinstance(m['frames'],dict) else m['frames']) for e in frame['outputs'].values()]
                for key in ['scene_file','video']:
                    if isinstance(m.get(key),dict) and m[key].get('relative_path') and m[key].get('sha256'):rows.append(m[key])
                bad=[]
                for x in rows:
                    p=str(PurePosixPath(name).parent/x.get('path',x.get('relative_path')).replace(chr(92),'/'))
                    if p not in z.namelist() or sha(z.read(p))!=x['sha256'].lower():bad.append(p)
                a['checks'][name]={'checked':len(rows),'failed':bad}
            if name.endswith('rig_manifest.json'):
                a['root_samples']={}
                for frame in [12,17,22,23,28,33,44,55,56,61,66,67,72,77]:
                    key='rig-demo-001/poses/pose_%06d.json'%frame
                    x=json.loads(z.read(key))
                    a['root_samples'][key]=[x['motion'],x['phase'],{k:x['joints'][k] for k in ['root','foot.L','foot.R']}]
            if name.endswith('.md') and pat.startswith('CP-ANIM'):
                a.setdefault('sections',{})[name]=[l for l in raw.decode().splitlines() if l.startswith('#')]
print(json.dumps(report,ensure_ascii=False,indent=1))
