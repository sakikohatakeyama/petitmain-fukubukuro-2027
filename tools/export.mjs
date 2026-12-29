// 375px×2倍で書き出し: FVのjpg。 使い方: node tools/export.mjs
import {spawn,execFileSync} from 'node:child_process';import fs from 'node:fs';import os from 'node:os';import path from 'node:path';
const R=path.resolve(import.meta.dirname,'..'),T=fs.mkdtempSync(os.tmpdir()+'/pm-');
const ch=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--remote-debugging-port=0','--user-data-dir='+T,'--allow-file-access-from-files','about:blank'],{stdio:['ignore','ignore','pipe']});
const ws=await new Promise(r=>{let b='';ch.stderr.on('data',d=>{b+=d;const m=b.match(/ws:\S+/);m&&r(m[0])})});
const port=new URL(ws).port;
await Promise.all([['boys','9564601'],['girls','9664601']].map(async([g,n])=>{
 const t=await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`,{method:'PUT'})).json();
 const s=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>s.onopen=r);let id=0;const P={};
 s.onmessage=e=>{const m=JSON.parse(e.data);P[m.id]?.(m.result)};
 const c=(method,params={})=>new Promise(r=>{P[++id]=r;s.send(JSON.stringify({id,method,params}))});
 await c('Emulation.setDeviceMetricsOverride',{width:375,height:800,deviceScaleFactor:2,mobile:true});
 await c('Page.navigate',{url:'file://'+encodeURI(R)+`/${g}.html`});await new Promise(r=>setTimeout(r,1500));
 const v=(await c('Runtime.evaluate',{awaitPromise:true,returnByValue:true,expression:`document.fonts.ready.then(()=>(document.querySelectorAll('.blk').forEach(e=>e.style.minHeight=Math.ceil(e.getBoundingClientRect().height)+'px'),{w:document.documentElement.scrollWidth,h:document.documentElement.scrollHeight,b:[...document.querySelectorAll('.blk')].map(e=>{const r=e.getBoundingClientRect();return[e.id,r.top,r.height]})}))`})).result.value;
 const p=await c('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y:0,width:375,height:v.h,scale:1}});
 const png=`${T}/${g}.png`;fs.writeFileSync(png,Buffer.from(p.data,'base64'));
 execFileSync('python3',['-c',`import sys
from PIL import Image
Image.open(sys.argv[1]).convert('RGB').crop((0,0,750,int(float(sys.argv[3])*2))).save(sys.argv[2],quality=93,subsampling=0)`,png,`${R}/納品画像/${n}_lp1.jpg`,String(Math.ceil(v.b.at(-1)[1]+v.b.at(-1)[2]))]);
 console.log(g,'scrollWidth',v.w,'height',v.h);s.close()}));
ch.kill();
