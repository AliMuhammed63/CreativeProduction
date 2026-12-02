"""Creative Production Master | portable scene execution, verified media, atomic releases."""
import argparse, hashlib, html, json, math, os, re, shutil, subprocess, sys, tempfile, time, uuid
from pathlib import Path
from fractions import Fraction
import studio
ROOT=Path(__file__).resolve().parents[1]
ENGINES={'blender','remotion','hyperframes','motion-canvas','ffmpeg','offline'}
COLORS={'bg':'#182B30','fg':'#FFF1DC','accent':'#DC9363'}
# winget puts FFmpeg in WinGet\Links, which only reaches PATH in new shells; child processes inherit this.
LINKS=Path(os.getenv('LOCALAPPDATA',''))/'Microsoft/WinGet/Links'
if LINKS.is_dir() and str(LINKS) not in os.environ.get('PATH',''):os.environ['PATH']=str(LINKS)+os.pathsep+os.environ.get('PATH','')
WINDOWS_TOOLS={'blender':['Blender Foundation/Blender*/blender.exe'],'browser':['Google/Chrome/Application/chrome.exe','Microsoft/Edge/Application/msedge.exe']}
def tool(name):
    # Env override, then PATH, then common Windows install folders (winget does not add Blender to PATH).
    found=os.getenv('CREATIVE_'+name.upper()) or (shutil.which(name) if name!='browser' else shutil.which('chromium') or shutil.which('google-chrome') or shutil.which('chrome'))
    if found:return found
    for pattern in WINDOWS_TOOLS.get(name,[]):
        for base in filter(None,[os.getenv('ProgramFiles'),os.getenv('ProgramFiles(x86)'),os.getenv('LOCALAPPDATA')]):
            hits=sorted(Path(base).glob(pattern))
            if hits:return str(hits[-1])
    return ''
def read(p):return json.loads(p.read_text(encoding='utf8'))
def write(p,v):studio.write(p,v)
def digest(p):return studio.sha(p)
def cmd(args,cwd=None,log=None,env=None):
    result=subprocess.run(list(map(str,args)),cwd=cwd,env={**os.environ,'DO_NOT_TRACK':'1','HYPERFRAMES_NO_TELEMETRY':'1',**(env or {})},stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=86400)
    out=result.stdout.decode(errors='replace')
    if log:log.write_text(out,encoding='utf8')
    if result.returncode:raise RuntimeError(out[-2400:])
    return out
def files(root):
    return [p for p in sorted(root.rglob('*')) if p.is_file()]
def local(project,name,folder='assets',directory=False):
    base=(project/folder).resolve();rel=Path(name)
    p=(project/rel).resolve()
    if rel.is_absolute() or '..' in rel.parts or not p.is_relative_to(base) or not (p.is_dir() if directory else p.is_file()): raise ValueError('Missing or unsafe project resource: '+name)
    return p
def integer(v,minimum,maximum):
    if type(v)!=int or not minimum<=v<=maximum:raise ValueError(f'Expected integer {minimum}..{maximum}, got {v!r}')
def validate(project):
    d=read(project/'project.json')
    for k in ['width','height']:integer(d[k],180,7680)
    if min(d['width'],d['height'])>4320 or (d['width']|d['height'])%2:raise ValueError('Even canvas up to UHD 8K required')
    integer(d['fps'],12,60);integer(len(d['shots']),1,200)
    if not all(re.fullmatch('#[A-Fa-f0-9]{6}',d['theme'][k]) for k in COLORS):raise ValueError('Invalid theme')
    names=set();total=0
    for s in d['shots']:
        if s['engine'] not in ENGINES or not re.fullmatch('[a-z][a-z0-9-]{0,47}',s['id']) or s['id'] in names:raise ValueError('Invalid shot id/engine')
        names.add(s['id']);integer(s['frames'],2,d['fps']*600);total+=s['frames']
        if not isinstance(s['title'],str) or not s['title'].strip():raise ValueError('Missing shot title')
        if s.get('source'):local(project,s['source'])
        if s['engine']=='ffmpeg' and not s.get('source'):raise ValueError('Footage requires source')
        if s.get('lut'):local(project,s['lut'])
        if s.get('native'):local(project,s['native'],'native',True)
        for field in ('fadeIn','fadeOut'):integer(s.get(field,0),0,s['frames']//2)
        integer(s.get('first',1),1,10000000);integer(s.get('inFrame',0),0,10000000)
        integer(s.get('samples',12),1,4096)
    if total>d['fps']*3600:raise ValueError('Project exceeds one hour')
    end=0
    for c in d.get('captions',[]):
        integer(c['start'],end,total-1);integer(c['end'],c['start']+1,total);end=c['end']
        if not c['text'].strip():raise ValueError('Empty caption')
    for a in d.get('audio',[]):
        local(project,a['path']);integer(a.get('start',0),0,total-1)
        if not 0<=a.get('gain',1)<=4:raise ValueError('Gain outside 0..4')
    return d
def probe(path):
    return json.loads(cmd(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',path]))
def check(path,d,count,final=False):
    q=probe(path);v=next(s for s in q['streams'] if s['codec_type']=='video')
    tests={'size':[v['width'],v['height']]==[d['width'],d['height']],'fps':Fraction(v['avg_frame_rate'])==d['fps'],'frames':int(v['nb_read_frames'])==count,'duration':abs(float(q['format']['duration'])-count/d['fps'])<=1.1/d['fps']}
    report={'frames':count,'fps':d['fps'],'size':[v['width'],v['height']],'checks':tests,'sha256':digest(path)}
    if final:
        a=next((s for s in q['streams'] if s['codec_type']=='audio'),None)
        tests.update(audio=bool(a)==bool(d.get('audio')),codec=v['codec_name']=='h264' and v['pix_fmt']=='yuv420p',color=all(v.get(k)=='bt709' for k in ('color_space','color_transfer','color_primaries')))
        if a:
            tests['sound_format']=int(a['sample_rate'])==48000 and a['codec_name']=='aac'
            tests['sound_length']=abs(float(a['duration'])-count/d['fps'])<max(.05,1.1/d['fps'])
            log=cmd(['ffmpeg','-nostats','-i',path,'-vn','-af','loudnorm=print_format=json','-f','null','-'])
            stats=json.loads(log[log.rindex('{'):log.rindex('}')+1]);report['measured_audio']=stats
            tests['loudness']=math.isfinite(float(stats['input_i']))
            if 'maxTruePeak' in d:tests['peak']=float(stats['input_tp'])<=d['maxTruePeak']
        cmd(['ffmpeg','-v','error','-xerror','-i',path,'-f','null','-']);tests['full_decode']=True
    if not all(tests.values()):raise ValueError('QC failure '+json.dumps(tests))
    return report
def plan(d):
    offset=0;timeline=[]
    for s in d['shots']:
        timeline.append({'id':s['id'],'engine':s['engine'],'start':offset,'end':offset+s['frames'],'title':s['title']});offset+=s['frames']
    return {'title':d['title'],'shots':timeline,'frames':offset,'fps':d['fps']}
def key(project,d,s):
    h=hashlib.sha256(json.dumps([d['width'],d['height'],d['fps'],d['theme'],d.get('toolchain','v1'),s],sort_keys=True).encode())
    paths=[Path(__file__),ROOT/'scripts/orbit.py',ROOT/'scripts/offline.py',ROOT/'browser/render.mjs',ROOT/'runtime/package-lock.json',ROOT/'browser/package-lock.json',*files(ROOT/'browser/templates')]
    for k in ('source','lut'):
        if s.get(k):paths.append(local(project,s[k]))
    if s.get('native'):paths.extend(files(local(project,s['native'],'native',True)))
    for p in paths:h.update(p.name.encode());h.update(digest(p).encode())
    return h.hexdigest()
def render(project,d,s,browser):
    base=project/'cache'/s['id']/key(project,d,s);base.mkdir(parents=True,exist_ok=True)
    out=base/'plate.mp4';receipt=base/'render.json'
    if out.exists() and receipt.exists() and read(receipt)['sha256']==digest(out):return out,'hit'
    src=base/'source';src.mkdir(exist_ok=True)
    e=s['engine'];fps=d['fps'];n=s['frames'];w=d['width'];h=d['height']
    native=local(project,s['native'],'native',True) if s.get('native') else None
    spec={k:d[k] for k in ('width','height','fps','theme')};spec['shot']=s
    write(src/'spec.json',spec)
    ff=['ffmpeg','-nostdin','-v','error','-y']
    log=base/'engine.log'
    if e in ('motion-canvas','remotion'):
        template=ROOT/'browser/templates'/('canvas' if e=='motion-canvas' else 'web')
        shutil.copytree(template,src,dirs_exist_ok=True)
        if native:shutil.copytree(native,src,dirs_exist_ok=True)
        cmd(['node',ROOT/'browser/render.mjs',e,src,base/'raw.mp4',browser],log=log)
        inp=['-i',base/'raw.mp4']
    elif e=='blender':
        blend=[local(project,s['source'])] if s.get('source') else []
        cmd([tool('blender') or 'blender','-b','--factory-startup','--disable-autoexec',*blend,'-t','4','--python-exit-code','1','--python',ROOT/'scripts/orbit.py','--',src],log=log)
        inp=['-framerate',fps,'-start_number',s.get('first',1),'-i',src/'frames/f-%04d.png']
    elif e=='hyperframes':
        gsap=ROOT/'runtime/node_modules/gsap/dist/gsap.min.js'
        shutil.copy2(gsap,src/'gsap.min.js')
        if native:shutil.copytree(native,src,dirs_exist_ok=True)
        else:
            t=d['theme'];title=html.escape(s['title']);sub=html.escape(s.get('subtitle',''))
            (src/'index.html').write_text(f'''<!doctype html><html><head><meta charset="UTF-8"><script src="gsap.min.js"></script><style>*{{box-sizing:border-box}}body{{margin:0}}main{{width:{w}px;height:{h}px;background:{t['bg']};color:{t['fg']};font: bold {min(w,h)*.115}px Arial;position:relative;display:block}}#t{{position:absolute;left:8%;top:32%;width:84%}}small{{position:absolute;left:8%;top:55%;font-size:{min(w,h)*.046}px;color:{t['accent']};margin-top:.7em}}</style></head><body><main data-composition-id="shot" data-start="0" data-duration="{n/fps}" data-width="{w}" data-height="{h}" data-fps="{fps}"><div id="t" class="clip" data-track-index="1" data-start="0" data-duration="{n/fps}">{title}</div><small>{sub}</small></main><script>let tl=gsap.timeline({{paused:true}});tl.fromTo('#t',{{opacity:0,y:24}},{{opacity:1,y:0,duration:.45}});window.__timelines={{shot:tl}};</script></body></html>''',encoding='utf8')
        cli=ROOT/'runtime/node_modules/hyperframes/bin/hyperframes.mjs'
        cmd(['node',cli,'render','--output',base/'raw.mp4','--fps',fps,'--workers','1','--no-browser-gpu','--no-best-effort'],cwd=src,log=log,env={'HYPERFRAMES_BROWSER_PATH':browser,'PRODUCER_HEADLESS_SHELL_PATH':browser})
        inp=['-i',base/'raw.mp4']
    elif e=='offline':
        legacy={'width':w,'height':h,'fps':fps,'theme':{'background':d['theme']['bg'],'foreground':d['theme']['fg'],'accent':d['theme']['accent'],'muted':'#A6B5B2','font':'DejaVu Sans'},'scene':{'id':s['id'],'kind':'title','title':s['title'],'subtitle':s.get('subtitle',''),'durationFrames':n}}
        write(src/'offline.json',legacy);cmd([sys.executable,ROOT/'scripts/offline.py',src/'offline.json',base/'raw.mp4'],log=log)
        inp=['-i',base/'raw.mp4']
    else:
        media=local(project,s['source'])
        inp=(['-loop','1','-framerate',fps] if media.suffix.lower() in ('.png','.jpg','.jpeg') else ['-ss',s.get('inFrame',0)/fps])+['-i',media]
    vf=[f'fps={fps}',f'scale={w}:{h}:force_original_aspect_ratio=decrease',f'pad={w}:{h}:(ow-iw)/2:(oh-ih)/2','setsar=1']
    if s.get('lut'):
        shutil.copy2(local(project,s['lut']),src/'grade.cube');vf.append('lut3d=grade.cube')
    for field,kind in [('fadeIn','in'),('fadeOut','out')]:
        length=s.get(field,0)
        if length:vf.append(f"fade=t={kind}:s={0 if kind=='in' else n-length}:n={length}")
    tmp=base/'partial.mp4'
    cmd(ff+inp+['-an','-vf',','.join(vf),'-frames:v',n,'-c:v','libx264','-crf','16','-threads','4','-pix_fmt','yuv420p','-video_track_timescale','90000',tmp],cwd=src)
    proof=check(tmp,d,n);os.replace(tmp,out);write(receipt,proof);return out,'rendered'
def run(project,browser):
    project=project.resolve();d=validate(project);timeline=plan(d)
    with studio.lock(project):
        write(project/'plan.json',timeline);records=[];sources=[]
        for s in d['shots']:
            f,state=render(project,d,s,browser);sources.append(f);records.append({'id':s['id'],'engine':s['engine'],'cache':state,'plate':f.relative_to(project).as_posix()})
        releases=project/'out'/'runs';releases.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory(dir=releases) as tmp:
            stage=Path(tmp); delivery=stage/'delivery';delivery.mkdir()
            for i,f in enumerate(sources):
                try:os.link(f,stage/f'{i}.mp4')
                except OSError:shutil.copy2(f,stage/f'{i}.mp4')
            (stage/'list.txt').write_text(''.join(f"file '{i}.mp4'\n" for i in range(len(sources))))
            video=delivery/'final.mp4';args=['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','1','-i','list.txt'];mix=[];labels=[]
            for i,a in enumerate(d.get('audio',[]),1):
                args+=['-i',local(project,a['path'])];delay=round(a.get('start',0)*1000/d['fps'])
                mix.append(f"[{i}:a]aresample=48000,volume={a.get('gain',1)},adelay={delay}:all=1[a{i}]");labels.append(f'[a{i}]')
            seconds=timeline['frames']/d['fps']
            if labels:
                mix.append(''.join(labels)+f'amix=inputs={len(labels)}:normalize=0,alimiter=limit=0.95:level=0,apad,atrim=duration={seconds}[sound]')
                args+=['-filter_complex',';'.join(mix),'-map','0:v:0','-map','[sound]','-c:a','aac','-b:a','192k','-ar','48000']
            else:args+=['-map','0:v:0','-an']
            cmd(args+['-t',seconds,'-c:v','copy','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1','-movflags','+faststart',video],cwd=stage)
            qc=check(video,d,timeline['frames'],True);write(delivery/'qc.json',qc);write(delivery/'timeline.json',timeline);write(delivery/'project.json',d);write(delivery/'sources.json',records)
            studio.captions({'fps':d['fps'],'captions':[{'startFrame':c['start'],'endFrame':c['end'],'text':c['text']} for c in d.get('captions',[])]},delivery)
            for s in timeline['shots']:
                cmd(['ffmpeg','-nostdin','-v','error','-ss',(s['start']+s['end'])/2/d['fps'],'-i',video,'-frames:v','1','-vf','scale=480:-2',delivery/(s['id']+'.jpg')])
            result=releases/uuid.uuid4().hex;os.replace(delivery,result)
        pointer={'release':result.relative_to(project).as_posix(),'sha256':qc['sha256']};write(project/'out/current.json',pointer);return pointer
def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='command',required=True)
    for name in ('doctor','run','plan','verify','start'):
        a=s.add_parser(name)
        if name!='doctor':a.add_argument('project',type=Path)
        if name=='run':a.add_argument('--browser',default=tool('browser'))
        if name=='start':a.add_argument('goal')
    a=p.parse_args()
    if a.command=='doctor':return {n:shutil.which(n) for n in ('ffmpeg','ffprobe','node','npm','rhubarb','piper')}|{'blender':tool('blender') or None,'browser':tool('browser') or None}|{'canvas_web':(ROOT/'browser/node_modules/vite').is_dir(),'hyperframes':(ROOT/'runtime/node_modules/hyperframes').is_dir()}
    root=a.project.resolve()
    if a.command=='start':
        root.mkdir(parents=True,exist_ok=True)
        if any(root.iterdir()):raise ValueError('Use an empty project folder')
        (root/'assets').mkdir();(root/'native').mkdir()
        write(root/'brief.json',{'goal':a.goal,'assumptions':[],'sources':[],'decisions':[]})
        return {'project':str(root),'next':'Author storyboard and project.json for this brief'}
    if a.command=='run':return run(root,a.browser)
    if a.command=='plan':return plan(validate(root))
    folder=root/read(root/'out/current.json')['release'];d=read(folder/'project.json');return check(folder/'final.mp4',d,plan(d)['frames'],True)
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8');sys.stderr.reconfigure(encoding='utf-8')
    try:print(json.dumps(main(),ensure_ascii=False,indent=2))
    except (ValueError,OSError,KeyError,RuntimeError,studio.Error) as ex:print(str(ex),file=sys.stderr);sys.exit(2)
