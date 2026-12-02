#!/usr/bin/env python3
"""Deterministic local motion pipeline; Python 3.11+ standard library."""
from __future__ import annotations
import argparse, contextlib, hashlib, json, math, os, re, shutil, subprocess, sys, tempfile, time, uuid
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parent.parent
VERSION='1.0.0'
ENGINES=('remotion','hyperframes','aftereffects','offline')
class Error(Exception):
 def __init__(self,code,message): self.code=code; super().__init__(message)
def fail(code,msg): raise Error(code,msg)
def read(p):
 try:
  if Path(p).stat().st_size>8*1024*1024: fail('INPUT_TOO_LARGE',str(p))
  return json.loads(Path(p).read_text(encoding='utf-8'))
 except (OSError,ValueError) as e: fail('INVALID_JSON',str(e))
def write(p,obj):
 p=Path(p); p.parent.mkdir(parents=True,exist_ok=True); t=p.with_name(p.name+'.'+uuid.uuid4().hex+'.tmp')
 try: t.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); os.replace(t,p)
 finally: t.unlink(missing_ok=True)
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''): h.update(b)
 return h.hexdigest()
def proc(args,cwd=None,log=None,timeout=600,extra_env=None):
 temp=ROOT/'runtime/node_modules/.ump-tmp'; temp.mkdir(parents=True,exist_ok=True); env=dict(os.environ); env['TMPDIR']=str(temp); env['DO_NOT_TRACK']='1'; env['HYPERFRAMES_NO_TELEMETRY']='1'; env.update(extra_env or {})
 try: r=subprocess.run(list(map(str,args)),cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=timeout,env=env)
 except FileNotFoundError: fail('DEPENDENCY_MISSING',str(args[0]))
 except subprocess.TimeoutExpired: fail('PROCESS_TIMEOUT',str(args[0]))
 if log: Path(log).parent.mkdir(parents=True,exist_ok=True); Path(log).write_text(r.stdout,encoding='utf-8')
 if r.returncode: fail('PROCESS_FAILED',r.stdout[-2400:])
 return r.stdout
def asset(project,rel):
 if not isinstance(rel,str) or not rel or '\\' in rel or Path(rel).is_absolute(): fail('UNSAFE_ASSET_PATH',str(rel))
 p=(project/rel).resolve(); base=(project/'assets').resolve(); cur=project
 for part in Path(rel).parts:
  cur=cur/part
  if part=='..' or cur.is_symlink(): fail('UNSAFE_ASSET_PATH',rel)
 if not p.is_relative_to(base) or not p.is_file(): fail('UNSAFE_OR_MISSING_ASSET',rel)
 return p
def integer(v,lo,hi,label):
 if isinstance(v,bool) or not isinstance(v,int) or not lo<=v<=hi: fail('PROJECT_INVALID',f'{label}: integer {lo}..{hi}')
def number(v,lo,hi,label):
 if isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) or not lo<=v<=hi: fail('PROJECT_INVALID',f'{label}: finite {lo}..{hi}')
def text(v,label,limit=300):
 if not isinstance(v,str) or not v.strip() or len(v)>limit or any(ord(c)<32 and c!='\n' for c in v): fail('PROJECT_INVALID',f'{label}: nonempty text up to {limit}')
def coordinate(p):
 if not isinstance(p,list) or len(p)!=2: fail('PROJECT_INVALID','Expected [longitude,latitude]')
 number(p[0],-180,180,'longitude'); number(p[1],-85,85,'latitude')
def polygons(g):
 t=g.get('type')
 if t=='FeatureCollection': return [p for f in g.get('features',[]) for p in polygons(f)]
 if t=='Feature': return polygons(g.get('geometry') or {})
 if t=='Polygon': return [g.get('coordinates',[])]
 if t=='MultiPolygon': return g.get('coordinates',[])
 fail('GEOJSON_UNSUPPORTED','Polygon/MultiPolygon or FeatureCollection required')
def validate(d,p):
 if not isinstance(d,dict) or d.get('schemaVersion')!=1: fail('PROJECT_INVALID','schemaVersion must be 1')
 text(d.get('title'),'title')
 for k,lo,hi in [('width',320,7680),('height',180,4320),('fps',12,60)]: integer(d.get(k),lo,hi,k)
 if d['width']%2 or d['height']%2: fail('PROJECT_INVALID','Even dimensions required')
 theme=d.get('theme',{})
 for k in ('background','foreground','accent','muted'):
  if not re.fullmatch(r'#[0-9a-fA-F]{6}',str(theme.get(k,''))): fail('PROJECT_INVALID','theme.'+k+' requires #RRGGBB')
 text(theme.get('font'),'font',120)
 if not re.fullmatch(r'[\w ,\-]+',theme['font'],re.UNICODE): fail('PROJECT_INVALID','Font must be a family name, not CSS/HTML')
 scenes=d.get('scenes')
 if not isinstance(scenes,list) or not 1<=len(scenes)<=200: fail('PROJECT_INVALID','1..200 scenes required')
 ids=set()
 for s in scenes:
  if not isinstance(s,dict) or not re.fullmatch(r'[a-z][a-z0-9-]{0,47}',str(s.get('id',''))): fail('PROJECT_INVALID','Invalid scene id')
  if s['id'] in ids: fail('PROJECT_INVALID','Duplicate scene id')
  ids.add(s['id'])
  if s.get('kind') not in ('title','card','map','footage','native') or s.get('engine','auto') not in (*ENGINES,'auto'): fail('PROJECT_INVALID','Unsupported kind/engine')
  integer(s.get('durationFrames'),12,d['fps']*600,'durationFrames'); text(s.get('title'),'scene title',140)
  if s['kind']=='native':
   folder=native_dir(p,s.get('nativeDir')); expected='entry.tsx' if engine(d,s)=='remotion' else 'index.html'
   if engine(d,s) in ('aftereffects','offline') or not (folder/expected).is_file(): fail('PROJECT_INVALID','Native scene requires engine entry')
  if 'subtitle' in s: text(s['subtitle'],'subtitle')
  if 'counter' in s: number(s['counter'],0,1000000,'counter')
  fields=s.get('fields',[])
  if not isinstance(fields,list) or len(fields)>3: fail('PROJECT_INVALID','At most 3 card fields')
  for f in fields:
   if not isinstance(f,list) or len(f)!=2: fail('PROJECT_INVALID','[label,value] fields required')
   text(f[0],'label',50); text(f[1],'value',80)
  if 'media' in s and asset(p,s['media']).suffix.lower() not in ('.png','.jpg','.jpeg','.mp4','.mov','.webm'): fail('PROJECT_INVALID','Unsupported media')
  if s['kind']=='card' and s.get('media') and Path(s['media']).suffix.lower() not in ('.png','.jpg','.jpeg'): fail('PROJECT_INVALID','Card media must be an image; use footage for video')
  if engine(d,s)=='offline' and s.get('media') and Path(s['media']).suffix.lower() not in ('.png','.jpg','.jpeg'): fail('FEATURE_UNSUPPORTED','Offline renderer supports still images only')
  if engine(d,s)=='offline' and theme['font']!='DejaVu Sans': fail('FEATURE_UNSUPPORTED','Offline reference renderer requires DejaVu Sans')
  if s['kind']=='footage' and not s.get('media'): fail('PROJECT_INVALID','footage needs media')
  if 'graphicsFps' in s:
   integer(s['graphicsFps'],1,d['fps'],'graphicsFps')
   if engine(d,s) not in ('remotion','offline') and s['graphicsFps']!=d['fps']: fail('FEATURE_UNSUPPORTED','graphicsFps requires Remotion or explicit offline renderer')
  if s['kind']=='map':
   pts=s.get('route',[])
   if not isinstance(pts,list) or not 2<=len(pts)<=10000: fail('PROJECT_INVALID','Map needs 2..10000 route points')
   for v in pts: coordinate(v)
   pins=s.get('pins',[])
   if len(pins)>8: fail('PROJECT_INVALID','At most 8 pins')
   for pin in pins: coordinate(pin.get('coordinate')); text(pin.get('label'),'pin',60)
   if s.get('geojson'):
    for poly in polygons(read(asset(p,s['geojson']))):
     for ring in poly:
      if len(ring)<4 or ring[0]!=ring[-1]: fail('PROJECT_INVALID','GeoJSON rings must close')
      for v in ring: coordinate(v)
   if 'zoom' in s: number(s['zoom'],1,5,'zoom')
   geometry(s,p,d['width'],d['height'])
 total=sum(s['durationFrames'] for s in scenes)
 if total>d['fps']*3600: fail('PROJECT_INVALID','Maximum duration 1 hour')
 last=0
 for c in d.get('captions',[]):
  integer(c.get('startFrame'),0,total-1,'caption start'); integer(c.get('endFrame'),c['startFrame']+1,total,'caption end'); text(c.get('text'),'caption',180)
  if c['startFrame']<last: fail('PROJECT_INVALID','Captions overlap/out of order')
  last=c['endFrame']
 for a in d.get('audio',[]):
  if asset(p,a.get('path')).suffix.lower() not in ('.wav','.mp3','.m4a','.aac','.flac'): fail('PROJECT_INVALID','Unsupported audio')
  number(a.get('gain',1),0,4,'gain'); integer(a.get('startFrame',0),0,total-1,'audio start')
 return d
def guard_output(p):
 for name in ('out','cache','generated','logs','ae-handoff'):
  base=p/name
  if base.is_symlink(): fail('UNSAFE_OUTPUT_PATH',name)
  if base.exists():
   for child in base.rglob('*'):
    if child.is_symlink(): fail('UNSAFE_OUTPUT_PATH',str(child.relative_to(p)))
 if (p/'.ultra-motion.lock').is_symlink(): fail('UNSAFE_OUTPUT_PATH','project lock')
def load(p):
 p=Path(p).resolve(); guard_output(p); return p,validate(read(p/'project.json'),p)
def route(t):
 t=t.casefold(); engine='aftereffects' if any(w in t for w in ('after effects','.aep','düzenlenebilir ae')) else 'hyperframes' if any(w in t for w in ('hyperframes','gsap','html')) else 'remotion'
 return {'engine':engine,'modules':['design',engine]+(['maps'] if any(w in t for w in ('harita','map','rota','route','geojson')) else []),'semanticAuthor':'host-agent','paidServicesInvoked':False}
def engine(d,s): return s.get('engine') if s.get('engine') in ENGINES else route(d.get('brief',''))['engine']
def plan(d):
 start=0; shots=[]
 for s in d['scenes']:
  shots.append({'id':s['id'],'engine':engine(d,s),'kind':s['kind'],'startFrame':start,'endFrame':start+s['durationFrames'],'modules':['design',engine(d,s)]+(['maps'] if s['kind']=='map' else [])}); start+=s['durationFrames']
 return {'totalFrames':start,'fps':d['fps'],'shots':shots,'dag':[{'id':'design','dependsOn':[]}]+[{'id':'render-'+s['id'],'dependsOn':['design']} for s in shots]+[{'id':'assemble','dependsOn':['render-'+s['id'] for s in shots]},{'id':'qc','dependsOn':['assemble']}],'interchange':'Full-frame SDR scene renders; cuts between engines'}
def demo(title):
 return {'schemaVersion':1,'title':title,'brief':'Kurgusal belgesel; harita ve bilgi kartı','width':1280,'height':720,'fps':30,'theme':{'background':'#0B1017','foreground':'#F2EEE7','accent':'#E33B4B','muted':'#84929F','font':'DejaVu Sans'},'scenes':[
 {'id':'opening','kind':'title','engine':'remotion','durationFrames':90,'title':title,'subtitle':'KURGUSAL BİR MOTION DESIGN ÇALIŞMASI'},
 {'id':'route','kind':'map','engine':'remotion','durationFrames':90,'title':'İZLERİN ROTASI','subtitle':'ŞEMATİK HARİTA · GERÇEK OLAY DEĞİLDİR','route':[[28.8,40.9],[28.85,40.95],[28.98,41.0],[29.1,41.03]],'pins':[{'coordinate':[28.8,40.9],'label':'BAŞLANGIÇ'},{'coordinate':[29.1,41.03],'label':'SON NOKTA'}],'zoom':1.12},
 {'id':'profile','kind':'card','engine':'hyperframes','durationFrames':90,'title':'BİR HİKÂYE\nBİRÇOK İZ','subtitle':'KURGUSAL DOSYA / 001','counter':58,'fields':[['KAYIT','58 İPUCU'],['ZAMAN','TEK BİR GECE'],['DURUM','ARAŞTIRILIYOR']]},
 {'id':'closing','kind':'title','engine':'hyperframes','durationFrames':90,'title':'AYRINTILAR\nHİKÂYEYİ DEĞİŞTİRİR','subtitle':'ULTRA PREMIUM / MOTION STUDIO'}],'audio':[],'captions':[]}
def initialize(p,title,selected='hyperframes'):
 p=Path(p).resolve()
 if p.exists() and any(p.iterdir()): fail('OUTPUT_EXISTS',str(p))
 (p/'assets').mkdir(parents=True,exist_ok=True); data=demo(title)
 if selected!='mixed':
  for scene in data['scenes']: scene['engine']=selected
 write(p/'project.json',data)
 (p/'DESIGN.md').write_text('Özgün kurgusal demo. Koyu mürekkep, kırmızı vurgu, kırık beyaz.\n30 fps; ease-out giriş, okunabilir bekleme. Varsayılan stutter yok.\n',encoding='utf-8')
 return {'status':'CREATED','project':str(p),'fictional':True}
def geometry(s,p,w,h):
 polys=polygons(read(asset(p,s['geojson']))) if s.get('geojson') else []
 allpts=s['route']+[pin['coordinate'] for pin in s.get('pins',[])]+[v for poly in polys for ring in poly for v in ring]
 if max(v[0] for v in allpts)-min(v[0] for v in allpts)>180: fail('GEOJSON_UNSUPPORTED','Antimeridian needs custom adapter')
 def merc(v): return [math.radians(v[0]),-math.log(math.tan(math.pi/4+math.radians(v[1])/2))]
 pts=list(map(merc,allpts)); minx,maxx=min(v[0] for v in pts),max(v[0] for v in pts); miny,maxy=min(v[1] for v in pts),max(v[1] for v in pts)
 scale=min(w*.64/max(maxx-minx,1e-6),h*.4/max(maxy-miny,1e-6))
 def project(v):
  x,y=merc(v); return [w/2+(x-(minx+maxx)/2)*scale,h*.54+(y-(miny+maxy)/2)*scale]
 return {'route':list(map(project,s['route'])),'polygons':[[list(map(project,ring)) for ring in poly] for poly in polys],'pins':[{'point':project(v['coordinate']),'label':v['label']} for v in s.get('pins',[])]}
def native_dir(p,rel):
 if not isinstance(rel,str) or not rel.startswith('native/') or '..' in Path(rel).parts: fail('UNSAFE_ASSET_PATH','Native sources must be in native/')
 cur=p
 for part in Path(rel).parts:
  cur=cur/part
  if cur.is_symlink(): fail('UNSAFE_ASSET_PATH','Native symlink')
 folder=(p/rel).resolve()
 if not folder.is_relative_to((p/'native').resolve()) or not folder.is_dir(): fail('UNSAFE_ASSET_PATH','Missing native directory')
 files=list(folder.rglob('*'))
 if len(files)>1000 or any(f.is_symlink() for f in files): fail('UNSAFE_ASSET_PATH','Native source too large or symlink')
 if sum(f.stat().st_size for f in files if f.is_file())>32*1024*1024: fail('INPUT_TOO_LARGE','Native scene >32MiB')
 if any(part in ('node_modules','.git') for f in files for part in f.relative_to(folder).parts): fail('PROJECT_INVALID','Do not bundle dependency trees in native scenes')
 return folder
def payload(d,s,p):
 v={k:d[k] for k in ('width','height','fps','theme')}; v['scene']=s
 if s['kind']=='map': v['geometry']=geometry(s,p,d['width'],d['height'])
 return v
@contextlib.contextmanager
def lock(p):
 f=p/'.ultra-motion.lock'
 try: fd=os.open(f,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
 except FileExistsError: fail('PROJECT_LOCKED','Verify recorded PID before removing stale lock')
 try: os.write(fd,json.dumps({'pid':os.getpid(),'created':time.time()}).encode()); os.close(fd); yield
 finally: f.unlink(missing_ok=True)
def generate(d,s,p,out):
 # Generated trees are disposable; authoritative custom edits belong in nativeDir.
 if out.exists(): shutil.rmtree(out)
 out.mkdir(parents=True,exist_ok=True)
 if s['kind']=='native':
  shutil.copytree(native_dir(p,s['nativeDir']),out,dirs_exist_ok=True); return
 write(out/'scene.json',payload(d,s,p))
 if s.get('media'):
  dest=out/s['media']; dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(asset(p,s['media']),dest)
 e=engine(d,s)
 if e=='offline': return
 if e=='remotion': shutil.copy2(ROOT/'assets/templates/remotion/entry.tsx',out/'entry.tsx')
 elif e=='hyperframes':
  gsap=ROOT/'runtime/node_modules/gsap/dist/gsap.min.js'
  if not gsap.exists(): fail('DEPENDENCY_MISSING','Install pinned runtime (INSTALL.md)')
  shutil.copy2(gsap,out/'gsap.min.js'); proc(['node',ROOT/'runtime/hyperframes.mjs',out/'scene.json',out])
 else: fail('AE_HOST_REQUIRED','Use ae-export; execute on licensed AE host')
def probe(p): return json.loads(proc(['ffprobe','-v','error','-show_streams','-show_format','-of','json',p]))
def qc(p,d,frames,decode=True):
 q=probe(p); v=next((s for s in q['streams'] if s['codec_type']=='video'),None)
 if not v: fail('QC_FAILED','No video')
 checks={'width':v['width']==d['width'],'height':v['height']==d['height'],'fps':abs(float(Fraction(v['avg_frame_rate']))-d['fps'])<.001,'duration':abs(float(q['format']['duration'])-frames/d['fps'])<=1.1/d['fps'],'frames':int(v.get('nb_frames',frames))==frames}
 if decode: proc(['ffmpeg','-v','error','-xerror','-i',p,'-f','null','-']); checks['decode']=True
 if not all(checks.values()): fail('QC_FAILED',json.dumps(checks))
 return {'status':'PASS','checks':checks,'sha256':sha(p),'visualReview':'REQUIRED','audioListening':'NOT_RUN'}
def key(d,s,p):
 h=hashlib.sha256(json.dumps({'engine':engine(d,s),'payload':payload(d,s,p)},sort_keys=True).encode())
 for f in [ROOT/'runtime/package-lock.json',ROOT/'runtime/render-remotion.mjs',ROOT/'runtime/hyperframes.mjs',ROOT/'assets/templates/remotion/entry.tsx',ROOT/'scripts/offline.py',Path(__file__)]: h.update(sha(f).encode())
 if s.get('media'): h.update(sha(asset(p,s['media'])).encode())
 if s['kind']=='native':
  folder=native_dir(p,s['nativeDir'])
  for f in sorted(folder.rglob('*')):
   if f.is_file(): h.update(str(f.relative_to(folder)).encode()); h.update(sha(f).encode())
 return h.hexdigest()
def render_scene(d,s,p,browser):
 e=engine(d,s)
 if e=='aftereffects': fail('AE_HOST_REQUIRED','JSX handoff only; no simulated AEP or render')
 k=key(d,s,p); cache=p/'cache'/s['id']/k; cache.mkdir(parents=True,exist_ok=True); output=cache/'scene.mp4'; record=cache/'render.json'
 if output.exists() and record.exists() and read(record).get('hash')==sha(output):
  try: qc(output,d,s['durationFrames'],False); return output,{'id':s['id'],'engine':e,'cache':'HIT'}
  except Error: pass
 dest=p/'generated'/s['id']; generate(d,s,p,dest); partial=cache/('partial-'+uuid.uuid4().hex+'.mp4'); log=p/'logs'/(s['id']+'.log')
 try:
  if e=='offline':
   contents=read(dest/'scene.json'); contents['projectRoot']=str(p); write(dest/'offline.json',contents); proc([sys.executable,ROOT/'scripts/offline.py',dest/'offline.json',partial],log=log)
  elif e=='remotion': proc(['node',ROOT/'runtime/render-remotion.mjs',dest,partial,browser or ''],log=log)
  else:
   binary=ROOT/'runtime/node_modules/.bin'/('hyperframes.cmd' if os.name=='nt' else 'hyperframes')
   if not binary.exists(): fail('DEPENDENCY_MISSING','Install HyperFrames runtime')
   args=[binary,'render','--output',partial,'--fps',d['fps'],'--workers','1','--no-browser-gpu','--no-best-effort']
   proc(args,cwd=dest,log=log,extra_env={'PRODUCER_HEADLESS_SHELL_PATH':browser} if browser else {})
  result=qc(partial,d,s['durationFrames']); os.replace(partial,output); write(record,{'key':k,'hash':result['sha256']})
 finally: partial.unlink(missing_ok=True)
 return output,{'id':s['id'],'engine':e,'cache':'MISS'}
def stamp(f,fps):
 m=round(f*1000/fps); return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02},{m%1000:03}'
def captions(d,out):
 v='\n\n'.join(f"{i+1}\n{stamp(c['startFrame'],d['fps'])} --> {stamp(c['endFrame'],d['fps'])}\n{c['text']}" for i,c in enumerate(d.get('captions',[])))
 (out/'captions.srt').write_text(v+'\n',encoding='utf-8'); (out/'captions.vtt').write_text('WEBVTT\n\n'+re.sub(r'(\d\d:\d\d:\d\d),(\d{3})',r'\1.\2',v)+'\n',encoding='utf-8')
def assemble(d,p,shots):
 out=p/'out'; out.mkdir(exist_ok=True); captions(d,out); stage=Path(tempfile.mkdtemp(prefix='assembly-',dir=p/'cache'))
 try:
  for i,src in enumerate(shots): shutil.copy2(src,stage/f'shot-{i}.mp4')
  (stage/'inputs.txt').write_text(''.join(f"file 'shot-{i}.mp4'\n" for i in range(len(shots))))
  args=['ffmpeg','-v','error','-y','-f','concat','-safe','1','-i','inputs.txt']; filters=[]
  for a in d.get('audio',[]): args+=['-i',asset(p,a['path'])]
  if d.get('captions'):
   shutil.copy2(out/'captions.srt',stage/'captions.srt'); filters.append("[0:v]subtitles=captions.srt:force_style='FontName=DejaVu Sans,FontSize=24,Outline=2,MarginV=28'[v]"); video='[v]'
  else: video='0:v'
  labels=[]
  for i,a in enumerate(d.get('audio',[]),1):
   delay=round(a.get('startFrame',0)*1000/d['fps']); filters.append(f"[{i}:a]aresample=48000,volume={a.get('gain',1)},adelay={delay}:all=1[a{i}]"); labels.append(f'[a{i}]')
  frames=sum(s['durationFrames'] for s in d['scenes'])
  if labels: filters.append(''.join(labels)+f'amix=inputs={len(labels)}:normalize=0,alimiter=limit=0.95:level=0,apad,atrim=duration={frames/d["fps"]}[a]')
  if filters: args+=['-filter_complex',';'.join(filters)]
  args+=['-map',video]
  if labels: args+=['-map','[a]','-c:a','aac','-b:a','256k','-ar','48000']
  args+=['-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-r',d['fps'],'-frames:v',frames,'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart','final.mp4']
  proc(args,cwd=stage,log=p/'logs/assembly.log'); result=qc(stage/'final.mp4',d,frames); os.replace(stage/'final.mp4',out/'final.mp4'); write(out/'qc.json',result)
  return out/'final.mp4',result
 finally: shutil.rmtree(stage)
def produce(p,browser):
 p,d=load(p)
 with lock(p):
  write(p/'plan.json',plan(d)); start=time.monotonic(); shots=[]; records=[]
  for s in d['scenes']:
   f,r=render_scene(d,s,p,browser); shots.append(f); records.append(r)
  f,q=assemble(d,p,shots); result={'status':'RENDERED_TECHNICAL_PASS','output':str(f),'shots':records,'elapsedSeconds':round(time.monotonic()-start,2),'qc':q,'creativeApproval':'NOT_IMPLIED'}; write(p/'out/run.json',result); return result
def ae_export(p):
 p,d=load(p); out=p/'ae-handoff'
 if out.exists(): fail('OUTPUT_EXISTS','Choose a new project/version for AE handoff')
 if any(s.get('graphicsFps',d['fps'])!=d['fps'] for s in d['scenes']): fail('FEATURE_UNSUPPORTED','AE exporter does not implement graphicsFps')
 if any(s['kind']=='native' for s in d['scenes']): fail('FEATURE_UNSUPPORTED','Native scenes cannot be converted losslessly to AE; import verified plates manually')
 out.mkdir(); d['projectRoot']='.'
 for s in d['scenes']:
  if s.get('media'):
   dest=out/s['media']; dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(asset(p,s['media']),dest)
 for s in d['scenes']:
  if s['kind']=='map': s['geometry']=geometry(s,p,d['width'],d['height'])
 template=(ROOT/'assets/templates/aftereffects/build.jsx').read_text(encoding='utf-8')
 (out/'build.jsx').write_text('var UMP_DATA = '+json.dumps(d,ensure_ascii=True)+';\n'+template,encoding='utf-8')
 result={'status':'JSX_GENERATED_NOT_EXECUTED','aepCreated':False,'script':str(out/'build.jsx'),'sourceHash':sha(p/'project.json'),'requires':'Licensed After Effects on macOS/Windows','knownDifferences':['font availability','antialiasing','captions/audio finalized separately','AE map exports route and labels; polygons/zoom are not converted']}; write(out/'handoff.json',result); return result
def inspect_video(src,out):
 src=Path(src).resolve(); out=Path(out).resolve()
 if out.exists(): fail('OUTPUT_EXISTS',str(out))
 q=probe(src); out.mkdir(parents=True); write(out/'metadata.json',q)
 proc(['ffmpeg','-v','error','-i',src,'-vf','fps=1,scale=640:-2',out/'frame-%04d.jpg'])
 raw=proc(['ffmpeg','-hide_banner','-i',src,'-vf',"select='gt(scene,0.25)',showinfo",'-an','-f','null','-'])
 write(out/'analysis.json',{'cutCandidatesSeconds':[float(x) for x in re.findall(r'pts_time:([0-9.]+)',raw)],'samplingSeconds':1,'semanticAnalysis':'HOST_REQUIRED','audioListening':'NOT_RUN'}); return {'status':'ANALYZED_TECHNICALLY','directory':str(out)}
def doctor():
 deps={n:shutil.which(n) for n in ('python3','node','npm','ffmpeg','ffprobe','chromium')}
 deps.update(remotion=(ROOT/'runtime/node_modules/@remotion/renderer').exists(),hyperframes=(ROOT/'runtime/node_modules/.bin/hyperframes').exists(),aftereffects='EXTERNAL_HOST_REQUIRED')
 return {'version':VERSION,'dependencies':deps,'paidEntitlements':'UNKNOWN','sourceLock':read(ROOT/'sources.lock.json')}
def main():
 parser=argparse.ArgumentParser(description=__doc__); sub=parser.add_subparsers(dest='cmd',required=True); sub.add_parser('doctor')
 a=sub.add_parser('route'); a.add_argument('--text',required=True)
 a=sub.add_parser('init'); a.add_argument('project'); a.add_argument('--title',default='GECE DOSYASI'); a.add_argument('--engine',choices=['remotion','hyperframes','mixed','offline'],default='hyperframes')
 for name in ('validate','plan','generate','run','ae-export'):
  a=sub.add_parser(name); a.add_argument('project')
  if name=='run': a.add_argument('--browser',default=shutil.which('chromium'))
 a=sub.add_parser('inspect'); a.add_argument('video'); a.add_argument('--out',required=True); a=parser.parse_args()
 try:
  if a.cmd=='doctor': result=doctor()
  elif a.cmd=='route': result=route(a.text)
  elif a.cmd=='init': result=initialize(a.project,a.title,a.engine)
  elif a.cmd=='run': result=produce(a.project,a.browser)
  elif a.cmd=='ae-export': result=ae_export(a.project)
  elif a.cmd=='inspect': result=inspect_video(a.video,a.out)
  else:
   p,d=load(a.project)
   if a.cmd=='validate': result={'status':'VALID','scenes':len(d['scenes'])}
   elif a.cmd=='plan': result=plan(d); write(p/'plan.json',result)
   else:
    with lock(p):
     for s in d['scenes']: generate(d,s,p,p/'generated'/s['id'])
    result={'status':'GENERATED'}
  print(json.dumps(result,ensure_ascii=False,indent=2)); return 0
 except Error as e: print(json.dumps({'status':'ERROR','code':e.code,'message':str(e)},ensure_ascii=False)); return 2
 except (OSError,ValueError,KeyError,TypeError) as e: print(json.dumps({'status':'ERROR','code':'INPUT_OR_IO_ERROR','message':str(e)},ensure_ascii=False)); return 2
if __name__=='__main__': sys.exit(main())
