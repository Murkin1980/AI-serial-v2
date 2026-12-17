import json,hashlib,pathlib,sys
from jsonschema import Draft202012Validator as V
P=pathlib.Path
read=lambda p:json.loads(P(p).read_text())
r=read('MCP-TOOLS-REGISTRY.json')
s=read('EXTERNAL-SOURCES-LOCK.json')['sources']
assert len(s)==12 and r['sha']==s[1]['sha']
assert all(len(x['sha'])==40 and all(len(f[1])==40 for f in x['files']) for x in s)
ts=r['tools']
assert len({t['name'] for t in ts})==42 and sum(t['scope']=='standard' for t in ts)==41
assert sum(t['source'].endswith('adapt-tools.ts') for t in ts)==5
for t in ts:
 V.check_schema(t['inputSchema'])
 assert set(t['inputSchema']['required'])<=t['inputSchema']['properties'].keys()
 assert '_opt' not in json.dumps(t['inputSchema'])
def valid(n,a):
 return V(next(t['inputSchema'] for t in ts if t['name']=='opentv_'+n)).is_valid(a)
assert valid('doctor',{}) and not valid('doctor',{'includeModelsSummary':1})
assert valid('stitch_video',{'projectId':'p','clipPaths':['a']})
assert not valid('stitch_video',{'projectId':'p','clipPaths':[]})
assert not valid('run_node',{'projectId':'p'})
assert len(read('COMPONENT-REUSE-MATRIX.json'))==20
print('PASS 12 snapshots, 41+1 unique names, 42 JSON Schema meta-checks, 5 schema examples, 20 mapping rows. Static only.')
if '--manifest' in sys.argv:
 for f in read('ARTIFACT-MANIFEST.json')['files']:
  b=P(f['name']).read_bytes()
  assert len(b)==f['bytes'] and hashlib.sha256(b).hexdigest()==f['sha256'],f
 print('PASS manifest')
