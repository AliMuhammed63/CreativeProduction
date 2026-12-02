import path from 'node:path';
import fs from 'node:fs';
import {bundle} from '@remotion/bundler';
import {selectComposition,renderMedia} from '@remotion/renderer';
const [dir,output,browser]=process.argv.slice(2);
if(!dir||!output) throw new Error('Usage: render-remotion.mjs scene-dir output [browser]');
const runtimeModules=path.join(import.meta.dirname,'node_modules');
const served=await bundle({entryPoint:path.join(dir,'entry.tsx'),publicDir:dir,
 webpackOverride:c=>({...c,resolve:{...c.resolve,modules:[runtimeModules,...(c.resolve?.modules||['node_modules'])]}})});
const browserExecutable=browser||undefined;
const composition=await selectComposition({serveUrl:served,id:'Scene',browserExecutable});
await renderMedia({composition,serveUrl:served,codec:'h264',outputLocation:output,
 browserExecutable,concurrency:2,crf:16,pixelFormat:'yuv420p',
 chromiumOptions:{gl:'swiftshader'},timeoutInMilliseconds:120000});
console.log(JSON.stringify({status:'RENDERED',frames:composition.durationInFrames,output}));
