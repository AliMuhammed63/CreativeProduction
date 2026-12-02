import fs from 'node:fs/promises';
import path from 'node:path';
import {createServer} from 'vite';
import puppeteer from 'puppeteer-core';
import {spawnSync} from 'node:child_process';
const [engine,source,output,executablePath]=process.argv.slice(2);
const work=await fs.mkdtemp(path.join(import.meta.dirname,'.render-'));
let server,browser,file;const original=process.cwd();
try{
 await fs.cp(source,work,{recursive:true});process.chdir(work);
 const options={root:work,server:{host:'127.0.0.1',port:0},logLevel:'error'};
 if(engine==='remotion')Object.assign(options,{configFile:false,optimizeDeps:{include:['remotion','react','react-dom','@remotion/web-renderer']}});
 server=await createServer(options); await server.listen();
 browser=await puppeteer.launch({executablePath,headless:true,protocolTimeout:900000});
 const page=await browser.newPage();page.on('pageerror',e=>console.error(e));
 if(engine==='remotion'){
 file=await fs.open(path.join(work,'plate.webm'),'wx');
 await page.exposeFunction('appendPart',async part=>file.writeFile(Buffer.from(part,'base64')));
 }
 await page.goto('http://127.0.0.1:'+server.httpServer.address().port+'/capture.html');
 await page.waitForFunction(()=>typeof window.capture==='function',{timeout:90000});
 await page.evaluate(async options=>window.capture(options),{production:process.env.CREATIVE_TEST_RENDER!=='1',license:process.env.REMOTION_PUBLIC_LICENSE_KEY||null});
 if(file){await file.close();file=null;}
 const input=engine==='remotion'?'plate.webm':'output/plate.mp4';
 const r=spawnSync('ffmpeg',['-nostdin','-v','error','-y','-i',input,'-an','-c:v','libx264','-crf','16','-threads','4','-pix_fmt','yuv420p',output],{stdio:'inherit'});
 if(r.status!==0)throw Error('Plate normalization failed');
}finally{await file?.close();await browser?.close();await server?.close();process.chdir(original);await fs.rm(work,{recursive:true,force:true});}
