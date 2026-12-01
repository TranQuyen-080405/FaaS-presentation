(function checkPage15Comparison(){
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const root=process.argv[2],out=path.join(root,'qa','page15-comparison');
fs.mkdirSync(out,{recursive:true});
const failures=[],states=[],motion=[];
const assert=(ok,r)=>{if(!ok)failures.push(r)};
(async()=>{
const browser=await chromium.launch({channel:'msedge',headless:true});
const page=await browser.newPage({viewport:{width:1280,height:768},reducedMotion:'reduce'});
const url=pathToFileURL(path.join(root,'index.html')).href;
const ready=async()=>{
 await page.waitForFunction(()=>window.deck?.isReady());
 await page.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));await Promise.all([...document.querySelectorAll('svg image')].map(e=>new Promise(resolve=>{const i=new Image();i.onload=resolve;i.onerror=resolve;i.src=e.href.baseVal})))});
};
for(const [width,height] of [[1280,720],[1920,1080]]){
 await page.setViewportSize({width,height:height+48});await page.goto(url);await ready();
 for(let step=0;step<4;step++){
  await page.evaluate(step=>deck.slide(14,0,step-1),step);await page.waitForTimeout(25);
  const row=await page.locator('#topic-12').evaluate(s=>{
   const visible=e=>!e.closest('.fragment:not(.visible)'),texts=[...s.querySelectorAll('svg text')].filter(visible);
   const bad=[],bounds=s.getBoundingClientRect(),scale=bounds.width/1280;
   for(const t of texts){
    const b=t.getBoundingClientRect();
    if(b.left<bounds.left-1||b.right>bounds.right+1||b.top<bounds.top-1||b.bottom>bounds.bottom+1)bad.push({kind:'outside-slide',text:t.textContent});
   }
   for(let a=0;a<texts.length;a++)for(let b=a+1;b<texts.length;b++){
    const x=texts[a].getBoundingClientRect(),y=texts[b].getBoundingClientRect();
    if(Math.min(x.right,y.right)-Math.max(x.left,y.left)>2*scale&&Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top)>2*scale)bad.push({kind:'text-overlap',a:texts[a].textContent,b:texts[b].textContent});
   }
   return {
    id:s.id,white:getComputedStyle(s).backgroundColor==='rgb(255, 255, 255)',
    visibleBars:[...s.querySelectorAll('.latency-bar')].filter(visible).length,
    references:[...s.querySelectorAll('.reference-measurements .figure-panel')].filter(visible).length,
    bullets:s.querySelectorAll('.topic-points li').length,
    bars:[...s.querySelectorAll('.benchmark-series')].map(g=>({service:g.closest('[data-service]').dataset.service,platform:g.dataset.platform,value:Number(g.dataset.valueMs),width:Number(g.querySelector('.latency-bar').getAttribute('width')),primitive:g.dataset.primitive})),
    referenceValues:[...s.querySelectorAll('.reference-measurements .figure-panel')].map(g=>({value:Number(g.dataset.valueMs),primitive:g.dataset.primitive})),
    bad
   };
  });
  assert(row.id==='topic-12'&&row.white&&row.visibleBars===[2,4,4,4][step]&&row.references===[0,0,2,2][step]&&row.bullets===0&&!row.bad.length,{kind:'layout',width,step,...row});
  const expected=[['S3','Lambda',108],['S3','EC2',106],['DynamoDB','Lambda',11],['DynamoDB','EC2',11]];
  assert(row.bars.length===4&&expected.every(([service,platform,value])=>row.bars.some(b=>b.service===service&&b.platform===platform&&b.value===value&&b.primitive==='write+read'&&Math.abs(b.width-value*560/120)<0.00001)),{kind:'paired-values-and-common-scale',width,step,bars:row.bars});
  assert(JSON.stringify(row.referenceValues)==='[{"value":303,"primitive":"invocation"},{"value":0.29,"primitive":"round-trip"}]',{kind:'reference-values',width,step});
  states.push({width,height,step,...row});
  await page.locator('#topic-12').screenshot({path:path.join(out,`${width}x${height}-step-${step}.png`)});
 }
}
await page.emulateMedia({reducedMotion:'no-preference'});await page.goto(url);await ready();
for(let step=0;step<4;step++){
 await page.evaluate(step=>deck.slide(14,0,step-1),step);await page.waitForTimeout(600);
 const first=await page.locator('#topic-12').evaluate(s=>({held:s.querySelectorAll('.hold-active').length,running:s.getAnimations({subtree:true}).filter(a=>a.playState==='running').length,opacity:[...s.querySelectorAll('.hold-active')].map(e=>getComputedStyle(e).strokeOpacity),widths:[...s.querySelectorAll('.latency-bar')].map(e=>e.getAttribute('width'))}));
 await page.waitForTimeout(320);
 const next=await page.locator('#topic-12').evaluate(s=>({opacity:[...s.querySelectorAll('.hold-active')].map(e=>getComputedStyle(e).strokeOpacity),widths:[...s.querySelectorAll('.latency-bar')].map(e=>e.getAttribute('width'))}));
 const changed=JSON.stringify(first.opacity)!==JSON.stringify(next.opacity),fixed=JSON.stringify(first.widths)===JSON.stringify(next.widths);
 assert(first.held===[1,1,2,2][step]&&first.running>0&&changed&&fixed,{kind:'reading-animation',step,...first,changed,fixed});
 motion.push({step,held:first.held,running:first.running,changed,fixed});
}
const source=fs.readFileSync(path.join(root,'slides','12-distributed-benchmark','script.md'),'utf8').split('### Speaker Script')[1].split(/\n### /)[0].trim();
const notes=await page.locator('#topic-12 aside.notes').textContent();
assert(notes.trim().split(/\s+/).join(' ')===source.split(/\s+/).join(' '),{kind:'speaker-notes-sync'});
await page.emulateMedia({reducedMotion:'reduce'});await page.waitForTimeout(70);
assert(await page.locator('#topic-12 .hold-active').count()===0,{kind:'reduced-motion'});
await page.locator('#topic-12 .topic-visual').screenshot({path:path.join(root,'slides','12-distributed-benchmark','assets','communication-comparison.png')});
await page.goto(url+'?print-pdf');await ready();await page.waitForFunction(()=>document.querySelectorAll('.pdf-page').length===28);
await page.pdf({path:path.join(root,'serverless-computing.pdf'),printBackground:true,preferCSSPageSize:true});
await browser.close();
fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify({states,motion,failures},null,2));
console.log(JSON.stringify({states:states.length,motion,failures}));
if(failures.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1)});
})();
