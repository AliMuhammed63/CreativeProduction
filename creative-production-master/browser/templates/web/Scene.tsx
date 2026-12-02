import React from 'react';
import {AbsoluteFill,useCurrentFrame} from 'remotion';
import spec from './spec.json';
export function Scene(){
 const f=useCurrentFrame(), {shot,theme,width:w,height:h}=spec;
 const t=1-Math.pow(1-Math.min(1,f/Math.max(1,spec.fps*.5)),3);
 return <AbsoluteFill style={{backgroundColor:theme.bg,color:theme.fg,fontFamily:'Arial,sans-serif',justifyContent:'center',padding:w*.09}}>
 <div style={{fontSize:Math.min(w,h)*.13,fontWeight:700,lineHeight:1.05,transform:'translateY('+((1-t)*h*.08)+'px)'}}>{shot.title}</div>
 <div style={{backgroundColor:theme.accent,width:w*.24*t,height:Math.max(2,h*.009),marginTop:h*.05}}/>
 <div style={{fontSize:Math.min(w,h)*.052,marginTop:h*.04,opacity:t}}>{shot.subtitle}</div></AbsoluteFill>
}
