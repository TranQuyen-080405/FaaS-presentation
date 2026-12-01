(function verifyScaleIn(){
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{
const root=process.argv[2],out=path.join(root,'qa','page07-scale-in');fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({channel:'msedge',headless:true}),p=await b.newPage({viewport:{width:1280,height:768},reducedMotion:'no-preference'});
const url=pathToFileURL(path.join(root,'index.html')).href;
const ready=async()=>{await p.waitForFunction(()=>window.deck?.isReady());await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));await Promise.all([...document.querySelectorAll('svg image')].map(e=>new Promise(r=>{const i=new Image();i.onload=r;i.onerror=r;i.src=e.href.baseVal})));});};
await p.goto(url);await ready();
const opacity=()=>p.locator('#topic-05 .elastic-instance').evaluateAll(es=>es.map(e=>Number(getComputedStyle(e).opacity)));
await p.evaluate(()=>deck.slide(6,0,1));await p.waitForTimeout(850);
const expanded=await opacity();
await p.locator('#topic-05').screenshot({path:path.join(out,'expanded.png')});
await p.evaluate(()=>deck.nextFragment());await p.waitForTimeout(180);
const during=await opacity();
await p.locator('#topic-05').screenshot({path:path.join(out,'retiring.png')});
await p.waitForTimeout(1000);
const retired=await opacity();
await p.locator('#topic-05').screenshot({path:path.join(out,'retired.png')});
const kept=await p.locator('#topic-05').evaluate(s=>[4,5].map(n=>Number(getComputedStyle(s.querySelector('[data-unit="'+n+'"]')).opacity)));
const reverse=await p.locator('#topic-05 [data-flow="autoscale-reclaim"]').evaluate(e=>({start:e.getPointAtLength(0).x,end:e.getPointAtLength(e.getTotalLength()).x}));
if(!expanded.every(x=>x===1)||!during.every(x=>x>0&&x<1)||!retired.every(x=>Math.abs(x-.4)<.001)||!kept.every(x=>x>.8)||reverse.start<=reverse.end)throw Error(JSON.stringify({expanded,during,retired,kept,reverse}));
await p.evaluate(()=>deck.prevFragment());await p.waitForTimeout(850);
const restored=await opacity();if(!restored.every(x=>x===1))throw Error('Backward navigation did not restore capacity');
await p.emulateMedia({reducedMotion:'reduce'});await p.evaluate(()=>deck.nextFragment());await p.waitForTimeout(40);
const reduced=await opacity();if(!reduced.every(x=>Math.abs(x-.4)<.001))throw Error('Reduced-motion retirement failed');
const layout=await p.locator('#topic-05').evaluate(s=>{
 const visible=e=>!e.closest('.fragment:not(.visible)')&&!e.closest('.elastic-instance'),es=[...s.querySelectorAll('svg text')].filter(visible),bad=[];
 for(let a=0;a<es.length;a++)for(let b=a+1;b<es.length;b++){const x=es[a].getBoundingClientRect(),y=es[b].getBoundingClientRect();if(Math.min(x.right,y.right)-Math.max(x.left,y.left)>3&&Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top)>3)bad.push([es[a].textContent,es[b].textContent]);}return bad;
});
if(layout.length)throw Error(JSON.stringify(layout));
await p.goto(url+'?print-pdf');await ready();await p.waitForFunction(()=>document.querySelectorAll('.pdf-page').length===28);
await p.pdf({path:path.join(root,'serverless-computing.pdf'),printBackground:true,preferCSSPageSize:true});
await b.close();const result={expanded,during,retired,kept,reverse,restored,reduced};fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify(result,null,2));console.log(JSON.stringify(result));
})().catch(e=>{console.error(e);process.exit(1)});
})();
