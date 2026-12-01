(function verifyStorageDirect(){
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{
const root=process.argv[2],out=path.join(root,'qa','page15-storage-direct');fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({channel:'msedge',headless:true}),p=await b.newPage({viewport:{width:1280,height:768},reducedMotion:'reduce'}),states=[],motion=[];
const url=pathToFileURL(path.join(root,'index.html')).href;
async function ready(){await p.waitForFunction(()=>window.deck?.isReady());await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));await Promise.all([...document.querySelectorAll('svg image')].map(e=>new Promise(r=>{const i=new Image();i.onload=r;i.onerror=r;i.src=e.href.baseVal})));});}
for(const [width,height]of[[1280,720],[1920,1080]]){
 await p.setViewportSize({width,height:height+48});await p.goto(url);await ready();
 for(let k=0;k<4;k++){
  await p.evaluate(k=>deck.slide(14,0,k-1),k);await p.waitForTimeout(25);
  const r=await p.locator('#topic-12').evaluate(s=>{
   const visible=e=>!e.closest('.fragment:not(.visible)'),texts=[...s.querySelectorAll('svg text')].filter(visible),r=s.getBoundingClientRect(),scale=r.width/1280,bad=[];
   for(const e of texts){const b=e.getBoundingClientRect();if(b.left<r.left-1||b.right>r.right+1||b.top<r.top-1||b.bottom>r.bottom+1)bad.push(['outside',e.textContent]);}
   for(let a=0;a<texts.length;a++)for(let b=a+1;b<texts.length;b++){const x=texts[a].getBoundingClientRect(),y=texts[b].getBoundingClientRect();if(Math.min(x.right,y.right)-Math.max(x.left,y.left)>3*scale&&Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top)>3*scale)bad.push(['overlap',texts[a].textContent,texts[b].textContent]);}
   const dir={};for(const e of s.querySelectorAll('[data-flow]')){const a=e.getPointAtLength(0),b=e.getPointAtLength(e.getTotalLength());dir[e.dataset.flow]={from:a.x,to:b.x};}
   return {bad,hasDynamo:s.textContent.includes('DynamoDB'),storageVisible:visible(s.querySelector('.with-storage')),directVisible:visible(s.querySelector('.without-storage')),directions:dir,storageMs:Number(s.querySelector('.with-storage').dataset.valueMs),directMs:Number(s.querySelector('.without-storage').dataset.valueMs),text:s.textContent};
  });
  if(r.bad.length||r.hasDynamo||r.storageVisible!==(k>=1)||r.directVisible!==(k>=2)||r.storageMs!==106||r.directMs!==.29||r.directions['storage-write'].from>=r.directions['storage-write'].to||r.directions['storage-read'].from<=r.directions['storage-read'].to||!r.text.includes('108 ms')||!r.text.includes('365'))throw Error(JSON.stringify({width,k,...r}));
  states.push({width,k,...r,text:undefined});await p.locator('#topic-12').screenshot({path:path.join(out,width+'-step-'+k+'.png')});
 }
}
await p.emulateMedia({reducedMotion:'no-preference'});await p.goto(url);await ready();
for(let k=0;k<4;k++){await p.evaluate(k=>deck.slide(14,0,k-1),k);await p.waitForTimeout(800);const first=await p.locator('#topic-12').evaluate(s=>({held:s.querySelectorAll('.hold-active').length,packets:s.querySelectorAll('.motion-packet').length,running:s.getAnimations({subtree:true}).filter(a=>a.playState==='running').length,positions:[...s.querySelectorAll('.motion-packet')].map(e=>[e.getAttribute('cx'),e.getAttribute('cy'),e.getAttribute('opacity')])}));await p.waitForTimeout(300);const second=await p.locator('#topic-12 .motion-packet').evaluateAll(es=>es.map(e=>[e.getAttribute('cx'),e.getAttribute('cy'),e.getAttribute('opacity')]));const moved=JSON.stringify(first.positions)!==JSON.stringify(second);if(first.held!==[1,1,1,2][k]||first.packets!==[0,2,2,4][k]||!first.running||(first.packets&&!moved))throw Error(JSON.stringify({k,...first,moved}));motion.push({k,held:first.held,packets:first.packets,moved});}
const script=fs.readFileSync(path.join(root,'slides','12-distributed-benchmark','script.md'),'utf8');if(script.includes('DynamoDB'))throw Error('DynamoDB remains in active script');
await p.emulateMedia({reducedMotion:'reduce'});await p.waitForTimeout(70);await p.locator('#topic-12 .topic-visual').screenshot({path:path.join(root,'slides','12-distributed-benchmark','assets','communication-comparison.png')});
await p.goto(url+'?print-pdf');await ready();await p.waitForFunction(()=>document.querySelectorAll('.pdf-page').length===28);
await p.pdf({path:path.join(root,'serverless-computing.pdf'),printBackground:true,preferCSSPageSize:true});
await b.close();fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify({states,motion},null,2));console.log(JSON.stringify({states:states.length,motion,values:[108,106,.29],relativeLatency:365,pdfPages:28}));
})().catch(e=>{console.error(e);process.exit(1)});
})();
