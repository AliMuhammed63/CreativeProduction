import React from 'react';
import {AbsoluteFill,Composition,Img,OffthreadVideo,registerRoot,staticFile,useCurrentFrame} from 'remotion';
import data from './scene.json';
const {width:w,height:h,fps,theme:t,scene:s}=data as any;
const path=(points:number[][])=>points.map((p,i)=>(i?'L':'M')+p.join(',')).join(' ');
const ease=(v:number)=>1-Math.pow(1-Math.max(0,Math.min(1,v)),3);
function Scene(){
 const frame=useCurrentFrame();
 const f=s.graphicsFps?Math.floor(frame*s.graphicsFps/fps)*fps/s.graphicsFps:frame;
 const p=ease(f/(fps*.65));
 const end=Math.min(1,(s.durationFrames-1-f)/(fps*.2));
 const small=w*.012;
 let body:React.ReactNode;
 const titleStyle:React.CSSProperties={fontWeight:900,letterSpacing:'-.035em',lineHeight:1.03,whiteSpace:'pre-line',margin:0};
 if(s.kind==='map'){
  const g=(data as any).geometry;
  const progress=ease((f-fps*.2)/(fps*1.8));
  // Distance-parametrized traveler, independent of point spacing.
  const lengths=g.route.slice(1).map((p:number[],i:number)=>Math.hypot(p[0]-g.route[i][0],p[1]-g.route[i][1]));
  let remaining=progress*lengths.reduce((a:number,b:number)=>a+b,0),dot=g.route[0];
  for(let i=0;i<lengths.length;i++){const q=lengths[i]?Math.min(1,remaining/lengths[i]):0;dot=g.route[i].map((v:number,j:number)=>v+(g.route[i+1][j]-v)*q);if(remaining<=lengths[i])break;remaining-=lengths[i];}
  body=<><div style={{position:'absolute',top:h*.16,left:w*.09}}><div style={{fontSize:small,color:t.accent,letterSpacing:4}}>COĞRAFİ ANLATIM</div><h1 style={{...titleStyle,fontSize:w*.049,marginTop:h*.016}}>{s.title}</h1></div>
  <svg width={w} height={h} style={{position:'absolute',inset:0}}><g transform={`translate(${w/2} ${h*.54}) scale(${1+(s.zoom-1||0)*p}) translate(${-w/2} ${-h*.54})`}>
   {g.polygons.map((poly:number[][][],i:number)=><path key={i} d={poly.map(path).join(' Z ')+' Z'} fill={t.accent} fillOpacity={.16} stroke={t.accent} strokeWidth={w*.001} fillRule="evenodd"/>)}
   <path d={path(g.route)} fill="none" stroke={t.muted} strokeOpacity={.25} strokeWidth={w*.003}/>
   <path d={path(g.route)} fill="none" stroke={t.accent} strokeWidth={w*.003} pathLength={1} strokeDasharray="1" strokeDashoffset={1-progress}/>
   <circle cx={dot[0]} cy={dot[1]} r={w*.006} fill={t.foreground}/>
   {g.pins.map((pin:any,i:number)=><g key={i}><circle cx={pin.point[0]} cy={pin.point[1]} r={w*.004} fill={t.accent}/><text x={pin.point[0]} y={pin.point[1]-h*.035} textAnchor="middle" fontSize={w*.013} fill={t.foreground}>{pin.label}</text></g>)}
  </g></svg><div style={{position:'absolute',left:w*.09,bottom:h*.17,fontSize:small,color:t.muted,letterSpacing:2}}>{s.subtitle}</div></>;
 }else if(s.kind==='card'){
  body=<div style={{position:'absolute',left:w*.09,right:w*.09,top:h*.2,display:'flex',gap:w*.055,alignItems:'center'}}>
   <div style={{width:w*.34,height:h*.52,border:`1px solid ${t.muted}55`,background:`linear-gradient(135deg,${t.accent}22,transparent)`,transform:'rotate(-3deg)',display:'flex',alignItems:'center',justifyContent:'center'}}>
    {s.media?<Img src={staticFile(s.media)} style={{width:'100%',height:'100%',objectFit:'cover'}}/>:<div style={{fontSize:w*.16,fontWeight:900,color:t.accent}}>{Math.round((s.counter??58)*ease(f/(fps*1.2)))}</div>}
   </div><div style={{flex:1}}><div style={{fontSize:small,color:t.accent,letterSpacing:3}}>{s.subtitle}</div><h1 style={{...titleStyle,fontSize:w*.045,marginTop:h*.022,marginBottom:h*.035}}>{s.title}</h1>{(s.fields||[]).map((v:string[],i:number)=><div key={i} style={{borderTop:`1px solid ${t.muted}44`,padding:`${h*.019}px 0`,display:'flex',justifyContent:'space-between',opacity:ease((f-fps*(.35+i*.15))/(fps*.35)),fontSize:w*.015}}><span style={{color:t.muted,letterSpacing:2}}>{v[0]}</span><strong>{v[1]}</strong></div>)}</div></div>;
 }else{
  body=<>{s.media&&(s.media.match(/\.(mp4|mov|webm)$/i)?<OffthreadVideo muted src={staticFile(s.media)} style={{position:'absolute',width:w,height:h,objectFit:'cover',opacity:.4}}/>:<Img src={staticFile(s.media)} style={{position:'absolute',width:w,height:h,objectFit:'cover',opacity:.4}}/>)}
  <div style={{position:'absolute',left:w*.1,right:w*.1,top:h*.32,transform:`translateY(${(1-p)*h*.06}px)`,opacity:p}}><div style={{fontSize:small,letterSpacing:4,color:t.accent,marginBottom:h*.035}}>MOTION / EDITORIAL</div><h1 style={{...titleStyle,fontSize:w*.061}}>{s.title}</h1><div style={{height:h*.006,width:w*.18*p,background:t.accent,marginTop:h*.045}}/><div style={{fontSize:small,color:t.muted,letterSpacing:2,marginTop:h*.03}}>{s.subtitle}</div></div></>;
 }
 return <AbsoluteFill style={{background:t.background,color:t.foreground,fontFamily:t.font,opacity:Math.max(0,end)}}><AbsoluteFill style={{backgroundImage:`linear-gradient(${t.muted}0a 1px,transparent 1px),linear-gradient(90deg,${t.muted}0a 1px,transparent 1px)`,backgroundSize:`${w/16}px ${w/16}px`}}/>
 <div style={{position:'absolute',top:h*.055,left:w*.055,fontSize:w*.01,color:t.muted,letterSpacing:3}}>● ULTRA MOTION</div><div style={{position:'absolute',top:h*.055,right:w*.055,fontSize:w*.01,color:t.muted,letterSpacing:2}}>{s.id.toUpperCase()}</div>{body}<div style={{position:'absolute',bottom:h*.055,left:w*.055,right:w*.055,borderTop:`1px solid ${t.muted}44`,paddingTop:h*.02,fontSize:w*.009,color:t.muted,letterSpacing:2}}>ORIGINAL DESIGN SYSTEM / 01</div></AbsoluteFill>;
}
registerRoot(()=> <Composition id="Scene" component={Scene} width={w} height={h} fps={fps} durationInFrames={s.durationFrames}/>);
