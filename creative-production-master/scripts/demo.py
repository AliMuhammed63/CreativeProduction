"""Create Eksen, an original five-engine product study, then render it."""
import argparse, array, json, math, os, sys, wave
from pathlib import Path
from PIL import Image,ImageDraw
import master
def init(root):
    root.mkdir(parents=True,exist_ok=True)
    if any(root.iterdir()):raise ValueError('Choose an empty demo directory')
    assets=root/'assets';assets.mkdir()
    w,h,fps=768,432,24
    theme={'bg':'#172B30','fg':'#FFF1DD','accent':'#DD975E'}
    im=Image.new('RGB',(w,h),theme['bg']);p=ImageDraw.Draw(im)
    for j in range(11):
        x=83+j*57
        p.arc((x-36,90,x+70,325),-93,93,fill=(110+j*11,119+j*5,115-j*3),width=6)
    im.save(assets/'profile.png')
    def shot(id,engine,title,frames,**args):return dict(id=id,engine=engine,title=title,frames=frames,**args)
    shots=[shot('isim','hyperframes','Eksen',48,subtitle='Kinetik heykel etüdü'),shot('cizgi','motion-canvas','Bir eksen, üç yörünge.',36),shot('heykel','blender','Bakır ve seramik',48,samples=6),shot('kesit','ffmpeg','Kesitten hacme',24,source='assets/profile.png',fadeIn=5),shot('son','remotion','Denge, hareketle.',48,subtitle='Bakır  /  Seramik  /  Işık')]
    duration=sum(s['frames'] for s in shots)/fps
    rate=48000; samples=array.array('h')
    for i in range(round(duration*rate)):
        t=i/rate;env=min(1,t*3,(duration-t)*2)
        x=.055*math.sin(2*math.pi*73.416*t)
        for start,hz in [(0,146.83),(.5,220),(1,293.66),(2,174.61),(3,261.63),(4,349.23),(5.25,196),(6,293.66),(7,392)]:
            dt=t-start
            if 0<=dt<3:x+=.22*min(1,dt*65)*math.exp(-dt*1.7)*(math.sin(2*math.pi*hz*dt)+.22*math.sin(2*math.pi*hz*2.01*dt))
        samples.append(round(32767*max(-1,min(1,x*env))))
    if sys.byteorder!='little':samples.byteswap()
    with wave.open(str(assets/'score.wav'),'wb') as f:
        f.setparams((1,2,rate,0,'NONE','not compressed'));f.writeframes(samples.tobytes())
    master.write(root/'project.json',dict(title='Eksen',width=w,height=h,fps=fps,theme=theme,shots=shots,audio=[{'path':'assets/score.wav'}],captions=[{'start':5,'end':42,'text':'Eksen. Kinetik heykel etüdü.'},{'start':53,'end':81,'text':'Bir eksen, üç yörünge.'},{'start':87,'end':128,'text':'Bakır halkalar bir eksen etrafında dönüyor.'},{'start':161,'end':198,'text':'Denge, hareketle.'}],maxTruePeak=-1))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('project',type=Path);p.add_argument('--prepare-only',action='store_true');p.add_argument('--browser',default=master.tool('browser'));a=p.parse_args();init(a.project)
    if not a.prepare_only:print(json.dumps(master.run(a.project,a.browser),indent=2))
