#!/usr/bin/env python3
"""Explicit Pillow/FFmpeg reference renderer; not Remotion or HyperFrames."""
import json,math,subprocess,sys,tempfile
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont

def render(data,output):
 w,h,fps=data['width'],data['height'],data['fps']; s=data['scene']; t=data['theme']; u=w/1280
 if s['kind']=='native': raise ValueError('Offline renderer cannot execute native browser scenes')
 def font(size,bold=False): return ImageFont.truetype('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf',max(9,int(size*u)))
 def ease(x): return 1-(1-max(0,min(1,x)))**3
 def label(draw,xy,value,size,color,bold=False,maxwidth=None):
  value=str(value); f=font(size,bold)
  if maxwidth:
   while draw.multiline_textbbox((0,0),value,font=f,spacing=8*u)[2]>maxwidth and f.size>int(15*u): f=ImageFont.truetype(f.path,f.size-1)
  draw.multiline_text(xy,value,font=f,fill=color,spacing=int(8*u))
 output=Path(output); output.parent.mkdir(parents=True,exist_ok=True)
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','pipe:0','-an','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','90000','-movflags','+faststart',str(output)]
 media=None
 if s.get('media'):
  p=Path(data['projectRoot'])/s['media']
  if p.suffix.lower() not in ('.png','.jpg','.jpeg'): raise ValueError('Offline footage supports images only; use native engine for video')
  media=Image.open(p).convert('RGB')
 with tempfile.TemporaryFile(dir=output.parent) as log:
  process=subprocess.Popen(cmd,stdin=subprocess.PIPE,stderr=log)
  try:
   for f in range(s['durationFrames']):
    gf=s.get('graphicsFps',fps); frame=math.floor(f*gf/fps)*fps/gf; p=ease(frame/(fps*.65))
    im=Image.new('RGB',(w,h),t['background']); dr=ImageDraw.Draw(im)
    for x in range(0,w,max(1,int(w/16))):dr.line([(x,0),(x,h)],fill='#121B24',width=1)
    for y in range(0,h,max(1,int(w/16))):dr.line([(0,y),(w,y)],fill='#121B24',width=1)
    label(dr,(w*.055,h*.055),'● ULTRA MOTION',13,t['muted']);label(dr,(w*.76,h*.055),s['id'].upper(),13,t['muted'])
    if s['kind']=='map':
     label(dr,(w*.09,h*.16),'COĞRAFİ ANLATIM',15,t['accent']);label(dr,(w*.09,h*.21),s['title'],56,t['foreground'],True,w*.82)
     g=data['geometry'];zoom=1+(s.get('zoom',1)-1)*p
     def point(v):return ((v[0]-w/2)*zoom+w/2,(v[1]-h*.54)*zoom+h*.54)
     for poly in g['polygons']:
      mask=Image.new('L',(w,h));md=ImageDraw.Draw(mask)
      for k,ring in enumerate(poly):md.polygon([point(v) for v in ring],fill=255 if k==0 else 0)
      fill=Image.new('RGB',(w,h),'#3B1722');im.paste(fill,(0,0),mask);dr=ImageDraw.Draw(im)
     pts=[point(v) for v in g['route']];dr.line(pts,fill=t['muted'],width=max(1,int(2*u)))
     lengths=[math.dist(a,b) for a,b in zip(pts,pts[1:])];remaining=ease((frame-fps*.2)/(fps*1.8))*sum(lengths);drawn=[pts[0]]
     for i,length in enumerate(lengths):
      q=min(1,remaining/length) if length else 0;dot=(pts[i][0]+(pts[i+1][0]-pts[i][0])*q,pts[i][1]+(pts[i+1][1]-pts[i][1])*q);drawn.append(dot)
      if remaining<=length:break
      remaining-=length
     dr.line(drawn,fill=t['accent'],width=max(2,int(4*u)));x,y=drawn[-1];dr.ellipse((x-6*u,y-6*u,x+6*u,y+6*u),fill=t['foreground'])
     for pin in g['pins']:
      x,y=point(pin['point']);dr.ellipse((x-4*u,y-4*u,x+4*u,y+4*u),fill=t['accent']);fnt=font(15,True);length=dr.textlength(pin['label'],font=fnt);dr.text((max(w*.06,min(w*.94-length,x-length/2)),y-h*.04),pin['label'],font=fnt,fill=t['foreground'])
     label(dr,(w*.09,h*.78),s.get('subtitle',''),13,t['muted'],False,w*.8)
    elif s['kind']=='card':
     box=(int(w*.09),int(h*.2),int(w*.43),int(h*.72));dr.rectangle(box,fill='#141D27',outline=t['muted'],width=1)
     if media:im.paste(media.resize((box[2]-box[0],box[3]-box[1])),box[:2]);dr=ImageDraw.Draw(im)
     else:label(dr,(w*.15,h*.32),round(s.get('counter',58)*ease(frame/(fps*1.2))),155,t['accent'],True,w*.27)
     label(dr,(w*.49,h*.2),s.get('subtitle',''),14,t['accent']);label(dr,(w*.49,h*.25),s['title'],50,t['foreground'],True,w*.42)
     for i,row in enumerate(s.get('fields',[])):
      if frame<fps*(.35+i*.15):continue
      y=h*(.5+i*.08);dr.line((w*.49,y,w*.91,y),fill='#33404E');label(dr,(w*.49,y+h*.018),row[0],14,t['muted']);label(dr,(w*.65,y+h*.018),row[1],16,t['foreground'],True,w*.25)
    else:
     if media:
      im=Image.blend(im,media.resize((w,h)),.35);dr=ImageDraw.Draw(im)
     y=h*.32+(1-p)*h*.06;label(dr,(w*.1,y),'MOTION / EDITORIAL',15,t['accent']);label(dr,(w*.1,y+h*.08),s['title'],68,t['foreground'],True,w*.8);dr.rectangle((w*.1,h*.66,w*.1+w*.18*p,h*.666),fill=t['accent']);label(dr,(w*.1,h*.72),s.get('subtitle',''),13,t['muted'],False,w*.8)
    dr.line((w*.055,h*.91,w*.945,h*.91),fill='#33404E');label(dr,(w*.055,h*.93),'ORIGINAL DESIGN SYSTEM / 01',11,t['muted'])
    opacity=min(p,max(0,(s['durationFrames']-1-f)/(fps*.2)))
    if opacity<1:im=Image.blend(Image.new('RGB',(w,h),t['background']),im,opacity)
    process.stdin.write(im.tobytes())
   process.stdin.close();result=process.wait(timeout=60)
   if result:log.seek(0);raise RuntimeError(log.read().decode()[-2000:])
  except BaseException:
   process.kill();process.wait();raise
 return {'status':'OFFLINE_REFERENCE_RENDERED','frames':s['durationFrames'],'output':str(output)}
if __name__=='__main__':
 try: print(json.dumps(render(json.loads(Path(sys.argv[1]).read_text(encoding='utf8')),sys.argv[2])))
 except Exception as e: print(json.dumps({'status':'ERROR','message':str(e)}));sys.exit(2)
