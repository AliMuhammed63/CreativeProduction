import {renderMediaOnWeb} from '@remotion/web-renderer';
import {Scene} from './Scene';
import d from './spec.json';
Object.assign(window,{capture:async ({production,license})=>{
 await document.fonts.ready;
 const {getBlob}=await renderMediaOnWeb({composition:{id:'Scene',component:Scene,fps:d.fps,width:d.width,height:d.height,durationInFrames:d.shot.frames},isProduction:production,licenseKey:license,container:'webm',videoCodec:'vp8',muted:true,hardwareAcceleration:'prefer-software',videoBitrate:'high'});
 const blob=await getBlob();
 for(let i=0;i<blob.size;i+=32768){
 const bytes=new Uint8Array(await blob.slice(i,i+32768).arrayBuffer());
 await window.appendPart(btoa(String.fromCharCode(...bytes)));
 }
}});
