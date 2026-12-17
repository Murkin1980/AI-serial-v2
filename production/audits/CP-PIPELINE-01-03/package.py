import hashlib,json,zipfile
from pathlib import Path
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
m=Path('ARTIFACT-MANIFEST.json')
files=sorted(p for p in Path('.').rglob('*') if p.is_file() and p!=m and '__pycache__' not in p.parts and '.git' not in p.parts)
m.write_text(json.dumps(dict(decision='REUSE_COMPONENT',status='PARTIAL',selfExcluded=True,files=[dict(name=p.as_posix(),bytes=p.stat().st_size,sha256=h(p)) for p in files]),indent=2))
z=Path('../AI-SERIAL-CP-PIPELINE-01-03-RESULTS.zip')
with zipfile.ZipFile(z,'w') as f:
 for p in files+[m]:
  f.writestr(zipfile.ZipInfo(p.as_posix(),(2026,12,17,0,0,0)),p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(z) as f:
 assert not f.testzip()
 assert all(f.read(n)==Path(n).read_bytes() for n in f.namelist())
print(len(files)+1,h(z))
