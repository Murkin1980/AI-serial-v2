"""Build a fixed-order archive in the parent directory. Run on a fresh package copy."""
from pathlib import Path
import hashlib,json,zipfile
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def collect():
    return sorted(p for p in Path('.').rglob('*') if p.is_file() and p.name not in ['manifest.json','SHA256SUMS.txt','AI-SERIAL-CP-ANIM-REVIEW-01.zip','AI-SERIAL-CP-ANIM-REVIEW-01.zip.sha256'] and '__pycache__' not in p.parts and not p.name.startswith('.'))
files=collect()
for p in files:
    if p.suffix=='.json':json.loads(p.read_bytes())
assert len(json.loads(Path('ANIMATION_CHECKPOINT_REGISTRY.json').read_bytes())['checkpoints'])==11
assert len(json.loads(Path('EVIDENCE_MATRIX.json').read_bytes()))==8
with zipfile.ZipFile('inputs/CP-ANIM-RESEARCH-01.zip') as z:
    assert not z.testzip() and len(z.namelist())==11
    assert len(json.loads(z.read('ANIMATION_SOURCE_REGISTRY.json'))['sources'])==67
meta=Path('manifest.json')
meta.write_text(json.dumps({'id':'CP-ANIM-REVIEW-01','branch':'work/cp-anim-review-01','base':'352f2ce81303f54220692ade1e8e3b42beb5707f','review':'BLOCKED','budget_usd':0,'files':[dict(path=str(x),bytes=x.stat().st_size,sha256=sha(x)) for x in files]},indent=2)+'\n')
files.append(meta)
s=Path('SHA256SUMS.txt');s.write_text(''.join(sha(x)+'  '+str(x)+'\n' for x in files));files.append(s)
target=Path('../AI-SERIAL-CP-ANIM-REVIEW-01.zip')
with zipfile.ZipFile(target,'w') as z:
    for p in files:z.writestr(zipfile.ZipInfo(str(p),(2026,12,17,0,0,0)),p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=6)
with zipfile.ZipFile(target) as z:assert z.testzip()==None and len(z.namelist())==len(files)
print(len(files),sha(target),target.stat().st_size)
