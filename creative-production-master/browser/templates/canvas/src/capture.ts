import {Renderer,Vector2} from '@motion-canvas/core';
import project from './project?project';
import d from '../spec.json';
Object.assign(window,{capture:async()=>{
 await document.fonts.ready;
 const renderer=new Renderer(project); let result=-1;
 renderer.onFinished.subscribe(status=>{result=status});
 await renderer.render({name:'plate',size:new Vector2(d.width,d.height),resolutionScale:1,range:[0,(d.shot.frames-1)/d.fps],fps:d.fps,colorSpace:'srgb',background:d.theme.bg,exporter:{name:'@motion-canvas/ffmpeg',options:{includeAudio:false,fastStart:true}}});
 if(result!==0)throw Error('Motion Canvas export result '+result);
}});
