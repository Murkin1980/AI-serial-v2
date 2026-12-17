"""Static parser. Run from directory containing the five pinned TS files by basename."""
import re,json,ast
from pathlib import Path
read=lambda n:Path(n+'.ts').read_text()
s=read('tools')
env={'true':True,'false':False,'NODE_RESOLUTIONS':ast.literal_eval(re.search(r'const NODE_RESOLUTIONS = (\[.*?\])',read('model-capabilities'))[1]),'CANVAS_REVISION_PATTERN':'^[0-9a-f]{64}$'}
env["WORKFLOW_TEMPLATE_CATEGORIES"]=ast.literal_eval(read("types").split("const WORKFLOW_TEMPLATE_CATEGORIES = ")[1].split(" as const")[0])
def parse(src):
 t=re.findall(r"""'(?:\\.|[^'\\])*'|\w+|[^\s]""",re.sub(r'(?m)^\s*//.*','',src))[::-1]
 def pop(k=None):
  a=t.pop()
  assert k is None or k==a,(k,a,t[-10:])
  return a
 def expr():
  a=pop()
  if a in ['{','[','(']:
   b={'{':'}','[':']','(':')'}[a]; v={} if a=='{' else []
   while t[-1]!=b:
    if a=='{':
     k=pop();pop(':');v[k]=expr()
    else:v.append(expr())
    if t[-1]==',':pop()
   pop();return v
  if a.startswith("'"):return ast.literal_eval(a)
  if a.isdigit():return int(a)
  v={} if a=='z' else json.loads(json.dumps(env[a]))
  while t and t[-1]=='.':
   pop();m=pop();args=expr();x=args[0] if args else None
   if m in ('string','boolean','number'):v={'type':m}
   elif m=='object':v={'type':'object','properties':x,'required':[k for k,u in x.items() if not u.pop('_opt',False)],'additionalProperties':False}
   elif m=='array':v={'type':'array','items':x}
   elif m=='record':v={'type':'object','additionalProperties':args[-1]}
   elif m=='enum':v={'type':'string','enum':x}
   elif m=='literal':v={'const':x}
   elif m=='int':v['type']='integer'
   elif m=='optional':v['_opt']=True
   elif m=='nullable':v={'anyOf':[v,{'type':'null'}]}
   elif m=='length':v.update(minItems=x,maxItems=x)
   elif m in ('min','max'):v[m+{'array':'Items','string':'Length'}.get(v.get('type'),'') if v.get('type') in ['array','string'] else m+'imum']=x
   elif m=='describe':v['description']=x
   elif m=='regex':v['pattern']=x
   elif m=='positive':v['exclusiveMinimum']=0
   elif m=='nonnegative':v['minimum']=0
   elif m=='url':v['format']='uri'
   elif m=='trim':v['x-trim']=True
   elif m not in ('unknown','finite'):raise ValueError(m)
  return v
 return expr()
for k in ['NODE_TYPE_ENUM','ASPECT_RATIO_ENUM','RESOLUTION_ENUM','STAGE_VECTOR','EXPECTED_REVISION_SCHEMA','TARGET_HANDLE_SCHEMA','ASSET_CATEGORY_ENUM','ASSET_ROLE_ENUM','STYLE_PRESETS_SCHEMA']:
 a=(s+read('preset-schema')).split('const '+k+' =')[1].replace('...TARGET_HANDLE_ALIASES.keys()',','.join(re.findall(r"\[('[^']+'),",s.split('const TARGET_HANDLE_ALIASES')[1].split(']);')[0])))
 env[k]=parse(a.split(';\n')[0])
tools=[]
for file in ['tools','adapt-tools']:
 src=read(file)
 for m in re.finditer(r"name: '(opentv_\w+)'",src):
  n=m[1];body=re.split(r"\n\s*name: 'opentv_|\n  \.\.\.createAdaptMcpTools|\n\];|\n};",src[m.start():])[0]
  head,handler=body.split('handler:',1)
  shape=re.split(r'\n\s*\w+Hint:',head.split('inputShape:')[1])[0].strip().rstrip(',')
  schema=parse('z.object('+shape+')')
  print(n,len(schema['properties']))
  tools.append(dict(name=n,scope='turn' if n.endswith('read_tool_result') else 'standard',purpose=re.search(r"title:\s*'([^']+)",head)[1],source='server/mcp/'+file+'.ts',line=src[:m.start()].count('\n')+1,inputSchema=schema,zod=shape,dependencies=sorted(set(re.findall(r'\b(?:deps|ffmpegMedia|ctx|services)\.\w+|\b\w+(?=\()',handler)) - set('if String Error Number map filter then catch for Boolean async return'.split())),status='VERIFIED_IN_SOURCE',runtime='NOT_VERIFIED'))
assert len(set(x['name'] for x in tools))==42
Path('parsed.json').write_text(json.dumps(tools))
labels="""URL входа и состояние авторизации|статус учётной записи|готовность среды и провайдеров|список проектов|новый проект и адрес просмотра|проект и активный холст|экспорт проекта|список холстов|созданный холст|граф и ревизия|данные узла|добавленный узел|изменённый узел|ID удалённого узла|созданная связь|изменения связей|граф и карта псевдонимов|задание узла или результат|задание графа или результат|каталог моделей|список ресурсов|ресурс и привязка к узлу|планы, тайминги, кадры и звук|метаданные медиа|собранный MP4|извлечённые сущности|список шаблонов|проект по шаблону|карточка задания|список заданий|результат запроса отмены|3D-ресурс GLB|виды 3D-сцены|адрес Studio и действие|состояние H3 или операции установки|сцена и параметры вида|страница результата вызова|analysis и reused|sources и totalCount|детали анализа|draft и возможный duplicatedFromRunId|workflow""".split('|')
for i,(t,label) in enumerate(zip(tools,labels,strict=True),1):
 provider=i in (18,19,26,38,41)
 account=i in (1,2,3,20)
 t.update(output=label,API='provider dependent' if provider else 'account/provider possible' if account else 'no mandatory key identified in handler',cost='unknown; deny' if provider or i==35 else 'no direct tariff identified; compute excluded',offline='unverified remote dependency' if provider or account else 'local inputs possible; no isolation proof',use='priority: metadata' if i==24 else 'candidate: ingest or finishing' if i in (22,23,25) else 'block at $0' if provider or i in (1,35) else 'optional; outside smoke scope')
 if i==35:t['offline']='start can download weights'
 if i==24:t['dependencies'].append('ffprobe');t['handlerConstraint']='filePath or projectId with relativePath or nodeId'
 if i==22:t['handlerConstraint']='sourcePath or assetRelativePath'
 if i==34:t['offline']='Studio or browser interaction; no isolation proof'
 if i==23:t['offline']='local file only; URL triggers download'
 if i==32:t['use']='exclude custom Sculta code'
 if i==37:t['use']='internal turn only'
 if i==25 or i==23:t['dependencies'].append('FFmpeg')
reg={'sha':'979c2eb0afb5dcd727b1d38895527fbc0f5c6e78','standard':41,'scoped_extra':1,'method':'Static Zod projection, not SDK output. Unknown keys restricted conservatively. Handler-level constraints still apply. Dependencies are lexical call hints, not a resolved graph. Output summaries refer to structuredContent + JSON text. Cost, keys and offline are risk assessments. No invocation.','tools':tools}
Path('MCP-TOOLS-REGISTRY.json').write_text(json.dumps(reg,ensure_ascii=False,indent=2))
