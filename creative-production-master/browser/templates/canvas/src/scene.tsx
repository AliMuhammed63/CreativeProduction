import {makeScene2D,Circle,Line,Txt} from '@motion-canvas/2d';
import {all,createRef,waitFor,easeInOutCubic} from '@motion-canvas/core';
import d from '../spec.json';
export default makeScene2D(function*(view){
 const ring=createRef<Circle>(), line=createRef<Line>(), text=createRef<Txt>();
 const {width:w,height:h,shot,theme}=d, duration=shot.frames/d.fps;
 view.fill(theme.bg);
 view.add(<Circle ref={ring} size={h*.43} y={-h*.12} lineWidth={h*.009} stroke={theme.accent} end={0}/>);
 view.add(<Line ref={line} points={[[-w*.3,0],[-w*.1,0],[0,-h*.15],[w*.1,h*.04],[w*.3,h*.04]]} stroke={theme.fg} lineWidth={h*.007} end={0}/>);
 view.add(<Txt ref={text} text={shot.title} fill={theme.fg} fontFamily="sans-serif" textAlign="center" width={w*.84} textWrap fontSize={Math.min(w,h)*.083} y={h*.28} opacity={0}/>);
 yield* all(ring().end(1,duration*.65,easeInOutCubic),line().end(1,duration*.7,easeInOutCubic),text().opacity(1,duration*.45));
 yield* waitFor(duration*.3);
});
