const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{
const root=process.argv[2],out=path.join(root,'qa','page05-vendor-database');fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({channel:'msedge',headless:true}),p=await b.newPage({viewport:{width:1280,height:768},reducedMotion:'reduce'});
const url=pathToFileURL(path.join(root,'index.html')).href;
async function ready(){await p.waitForFunction(()=>window.deck?.isReady());await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));await Promise.all([...document.querySelectorAll('svg image')].map(e=>new Promise(r=>{const i=new Image();i.onload=r;i.onerror=r;i.src=e.href.baseVal})));});}
await p.goto(url);await ready();
const results=[];
for(let k=0;k<4;k++){
await p.evaluate(k=>deck.slide(4,0,k-1),k);await p.waitForTimeout(25);
const r=await p.locator('#topic-03').evaluate(s=>{
 const visible=e=>!e.closest('.fragment:not(.visible)'),texts=[...s.querySelectorAll('svg text')].filter(visible),bad=[];
 for(let a=0;a<texts.length;a++)for(let b=a+1;b<texts.length;b++){
 const x=texts[a].getBoundingClientRect(),y=texts[b].getBoundingClientRect();
 if(Math.min(x.right,y.right)-Math.max(x.left,y.left)>2&&Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top)>2)bad.push([texts[a].textContent,texts[b].textContent]);
 }
 const frame=s.querySelector('.vendor-boundary').getBBox();
 const contained=[...s.querySelectorAll('.diagram-unit[data-step="1"]>rect')].every(e=>{const r=e.getBBox();return r.x>frame.x&&r.y>frame.y&&r.x+r.width<frame.x+frame.width&&r.y+r.height<frame.y+frame.height});
 const dirs={};for(const id of ['db-write','db-read','client-read']){const e=s.querySelector('[data-flow="'+id+'"]'),a=e.getPointAtLength(0),z=e.getPointAtLength(e.getTotalLength());dirs[id]={start:{x:a.x,y:a.y},end:{x:z.x,y:z.y}};}
 return {bad,contained,dirs};
});
if(r.bad.length||!r.contained||r.dirs['db-write'].start.y>=r.dirs['db-write'].end.y||r.dirs['db-read'].start.y<=r.dirs['db-read'].end.y||r.dirs['client-read'].end.y!==24)throw Error(JSON.stringify(r));
results.push(r);await p.locator('#topic-03').screenshot({path:path.join(out,'step-'+k+'.png')});
}
await p.emulateMedia({reducedMotion:'no-preference'});await p.waitForTimeout(700);
const packets=await p.locator('#topic-03 .motion-packet').count();if(packets!==3)throw Error('Expected three read/write packets; got '+packets);
await p.emulateMedia({reducedMotion:'reduce'});await p.waitForTimeout(60);
await p.locator('#topic-03 .topic-visual').screenshot({path:path.join(root,'slides','03-execution-flow','assets','diagram-on-slide.png')});
await p.goto(url+'?print-pdf');await ready();await p.waitForFunction(()=>document.querySelectorAll('.pdf-page').length===28);
await p.pdf({path:path.join(root,'serverless-computing.pdf'),printBackground:true,preferCSSPageSize:true});
await b.close();fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify({results,packets},null,2));console.log('Page 5: frame containment, arrow directions, text layout and animation passed. PDF updated.');
})().catch(e=>{console.error(e);process.exit(1)});
