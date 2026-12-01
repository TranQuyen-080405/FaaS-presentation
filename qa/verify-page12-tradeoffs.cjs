(function checkDetailedTradeoffs(){
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const root=process.argv[2],out=path.join(root,'qa','page12-tradeoffs');fs.mkdirSync(out,{recursive:true});
const failures=[],states=[],motion=[];
const assert=(ok,x)=>{if(!ok)failures.push(x)};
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
  await page.evaluate(step=>deck.slide(11,0,step-1),step);await page.waitForTimeout(30);
  const row=await page.locator('#topic-09').evaluate(s=>{
   const visible=e=>!e.closest('.fragment:not(.visible)');
   const texts=[...s.querySelectorAll('svg text')].filter(visible),bounds=s.getBoundingClientRect(),scale=bounds.width/1280,bad=[];
   for(const e of texts){
    const b=e.getBoundingClientRect();
    if(b.left<bounds.left-1||b.right>bounds.right+1||b.top<bounds.top-1||b.bottom>bounds.bottom+1)bad.push({kind:'outside-slide',text:e.textContent});
   }
   for(let a=0;a<texts.length;a++)for(let b=a+1;b<texts.length;b++){
    const x=texts[a].getBoundingClientRect(),y=texts[b].getBoundingClientRect();
    if(Math.min(x.right,y.right)-Math.max(x.left,y.left)>2*scale&&Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top)>2*scale)bad.push({kind:'text-overlap',a:texts[a].textContent,b:texts[b].textContent});
   }
   return {
    white:getComputedStyle(s).backgroundColor==='rgb(255, 255, 255)',
    scenes:[...s.querySelectorAll('.tradeoff-scene')].filter(visible).length,
    visibleUnits:[...s.querySelectorAll('.diagram-unit')].filter(visible).length,
    units:s.querySelectorAll('.diagram-unit').length,
    paths:[...s.querySelectorAll('[data-flow]')].map(e=>e.dataset.flow),
    blockedHasMotion:s.querySelector('.blocked-link').hasAttribute('data-flow'),
    bullets:s.querySelectorAll('.topic-points li').length,bad
   };
  });
  assert(row.white&&row.scenes===[1,2,3,3][step]&&row.visibleUnits===[7,10,13,13][step]&&row.units===13&&row.paths.length===10&&!row.blockedHasMotion&&row.bullets===0&&!row.bad.length,{kind:'diagram-layout',width,step,...row});
  states.push({width,height,step,...row});
  await page.locator('#topic-09').screenshot({path:path.join(out,`${width}x${height}-step-${step}.png`)});
 }
}
await page.setViewportSize({width:1280,height:768});
await page.emulateMedia({reducedMotion:'no-preference'});await page.goto(url);await ready();
for(let step=0;step<4;step++){
 await page.evaluate(step=>deck.slide(11,0,step-1),step);await page.waitForTimeout(800);
 const first=await page.locator('#topic-09').evaluate(s=>({held:s.querySelectorAll('.hold-active').length,packets:s.querySelectorAll('.motion-packet').length,hiddenPackets:s.querySelectorAll('.fragment:not(.visible) .motion-packet').length,blockedPackets:[...s.querySelectorAll('.blocked-link,.blocked-cross')].some(e=>e.nextElementSibling?.classList.contains('motion-packet')),positions:[...s.querySelectorAll('.motion-packet')].map(e=>[e.getAttribute('cx'),e.getAttribute('cy'),e.getAttribute('opacity')])}));
 await page.waitForTimeout(400);
 const second=await page.locator('#topic-09').evaluate(s=>[...s.querySelectorAll('.motion-packet')].map(e=>[e.getAttribute('cx'),e.getAttribute('cy'),e.getAttribute('opacity')]));
 const moved=JSON.stringify(first.positions)!==JSON.stringify(second);
 const row={step,...first,moved};motion.push(row);
 assert(first.held===[7,1,1,3][step]&&first.packets===[6,2,2,10][step]&&!first.hiddenPackets&&!first.blockedPackets&&moved,{kind:'flow-animation',...row});
}
const source=fs.readFileSync(path.join(root,'slides','09-architectural-trade-offs','script.md'),'utf8').split('### Speaker Script')[1].split(/\n### /)[0].trim();
const notes=await page.locator('#topic-09 aside.notes').textContent();
assert(notes.trim().split(/\s+/).join(' ')===source.split(/\s+/).join(' ')&&source.split(/\n\s*\n/).length===4,{kind:'notes-and-paragraphs'});
await page.emulateMedia({reducedMotion:'reduce'});await page.waitForTimeout(80);
assert(await page.locator('#topic-09 .motion-packet,#topic-09 .hold-active').count()===0,{kind:'reduced-motion'});
await page.locator('#topic-09 .topic-visual').screenshot({path:path.join(root,'slides','09-architectural-trade-offs','assets','diagram-on-slide.png')});
await page.goto(url+'?print-pdf');await ready();await page.waitForFunction(()=>document.querySelectorAll('.pdf-page').length===28);
await page.pdf({path:path.join(root,'serverless-computing.pdf'),printBackground:true,preferCSSPageSize:true});
await browser.close();
fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify({states,motion,failures},null,2));
console.log(JSON.stringify({states:states.length,motion:motion.map(({positions,...r})=>r),failures}));
if(failures.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1)});
})();
