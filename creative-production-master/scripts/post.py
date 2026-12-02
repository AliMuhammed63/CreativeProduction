"""Finish local sound, timed cues, review copies and an editable picture timeline."""
import argparse, json, os, subprocess, sys, tempfile
from pathlib import Path
import master
def cli(args,cwd=None,text=None):subprocess.run(list(map(str,args)),cwd=cwd,input=text,text=True,check=True)
def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='cmd',required=True)
    for name in ['webm','prores','otio','tts','transcribe','visemes']:
        a=sub.add_parser(name);a.add_argument('source',type=Path);a.add_argument('output',type=Path)
        if name in ['tts','transcribe']:a.add_argument('--model',required=True,type=Path)
        if name in ['transcribe','visemes']:a.add_argument('--language',default='tr')
    a=p.parse_args();target=a.output.resolve();src=a.source.resolve()
    if target.exists():raise FileExistsError(target)
    target.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        dest=Path(tmp)/target.name
        if a.cmd in ('webm','prores'):
            codec={'webm':['-c:v','libvpx-vp9','-crf','30','-b:v','0','-c:a','libopus'],'prores':['-c:v','prores_ks','-profile:v','3','-pix_fmt','yuv422p10le','-c:a','pcm_s24le']}[a.cmd]
            cli(['ffmpeg','-v','error','-i',src,'-map','0:v:0','-map','0:a?',*codec,'-threads','4',dest])
            cli(['ffmpeg','-v','error','-xerror','-i',dest,'-f','null','-'])
            def summary(path):
                q=master.probe(path);v=next(s for s in q['streams'] if s['codec_type']=='video')
                return (v['width'],v['height'],v['nb_read_frames'],any(s['codec_type']=='audio' for s in q['streams']))
            if summary(src)!=summary(dest):raise ValueError('Delivery geometry / frames / audio mismatch')
        elif a.cmd=='otio':
            import opentimelineio as ot
            folder=src/master.read(src/'out/current.json')['release'];d=master.read(folder/'project.json')
            timeline=ot.schema.Timeline(name=d['title']);track=ot.schema.Track(name='Picture',kind=ot.schema.TrackKind.Video);timeline.tracks.append(track)
            for s,r in zip(d['shots'],master.read(folder/'sources.json'),strict=True):
                f=src/r['plate'];span=ot.opentime.TimeRange(ot.opentime.RationalTime(0,d['fps']),ot.opentime.RationalTime(s['frames'],d['fps']))
                clip=ot.schema.Clip(name=s['title'],source_range=span);clip.media_reference=ot.schema.ExternalReference(target_url=f.as_uri(),available_range=span);track.append(clip)
            ot.adapters.write_to_file(timeline,str(dest))
            if len(ot.adapters.read_from_file(str(dest)).tracks[0])!=len(d['shots']):raise ValueError('OTIO roundtrip mismatch')
        elif a.cmd=='tts':
            if not a.model.is_file():raise ValueError('Local ONNX + config required')
            cli([sys.executable,'-m','piper','-m',a.model.resolve(),'-f',dest],text=src.read_text(encoding='utf8'))
            if not any(s['codec_type']=='audio' for s in master.probe(dest)['streams']):raise ValueError('No audio')
        elif a.cmd=='transcribe':
            from faster_whisper import WhisperModel
            if not a.model.is_dir():raise ValueError('Local CTranslate2 model required')
            model=WhisperModel(str(a.model.resolve()),device='cpu',compute_type='int8',local_files_only=True)
            import numpy as np
            pcm=subprocess.run(['ffmpeg','-nostdin','-v','error','-i',str(src),'-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True)
            segments,_=model.transcribe(np.frombuffer(pcm.stdout,dtype='<f4'),language=a.language,word_timestamps=True)
            data=[{'text':s.text,'start':s.start,'end':s.end,'words':[{'text':w.word,'start':w.start,'end':w.end} for w in s.words or []]} for s in segments]
            if not data:raise ValueError('No speech')
            master.write(dest,data)
        else:
            audio=Path(tmp)/'voice.wav';cli(['ffmpeg','-v','error','-i',src,'-ac','1','-ar','16000',audio])
            cli(['rhubarb','-r','pocketSphinx' if a.language=='en' else 'phonetic','-f','json','-o',dest,audio])
            if not master.read(dest)['mouthCues']:raise ValueError('No mouth cues')
        os.replace(dest,target)
    print(target)
if __name__=='__main__':main()
