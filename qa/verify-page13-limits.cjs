(function verifyLimitVisuals(){
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const root=process.argv[2],out=path.join(root,'qa','page13-lifetime-fix');fs.mkdirSync(out,{recursive:true});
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
  await page.evaluate(step=>deck.slide(12,0,step-1),step);await page.waitForTimeout(25);
  const result=await page.locator('#topic-10').evaluate(s=>{
   const visible=e=>!e.closest('.fragment:not(.visible)'),r=s.getBoundingClientRect(),scale=r.width/1280,bad=[];
   const texts=[...s.querySelectorAll('svg text')].filter(visible);
   for(const e of texts){
    const b=e.getBoundingClientRect();
    if(b.left<r.left-1||b.right>r.right+1||b.top<r.top-1||b.bottom>r.bottom+1)bad.push({kind:'outside-slide',text:e.textContent});
   }
   for(let a=0;a<texts.length;a++)for(let b=a+1;b<texts.length;b++){
    const x=texts[a].getBoundingClientRect(),y=texts[b].getBoundingClientRect();
    if(Math.min(x.right,y.right)-Math.max(x.left,y.left)>2*scale&&Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top)>2*scale)bad.push({kind:'text-overlap',a:texts[a].textContent,b:texts[b].textContent});
   }
   for(const g of s.querySelectorAll('.diagram-unit')){
    if(!visible(g))continue;
    const rect=g.querySelector(':scope > rect');if(!rect)continue;
    const cell=rect.getBoundingClientRect();
    for(const text of g.querySelectorAll(':scope > text')){
     const b=text.getBoundingClientRect();
     if(b.left<cell.left+2||b.right>cell.right-2||b.top<cell.top||b.bottom>cell.bottom)bad.push({kind:'text-outside-node',text:text.textContent});
    }
   }
   return {
    white:getComputedStyle(s).backgroundColor==='rgb(255, 255, 255)',
    scenes:[...s.querySelectorAll('.limit-scene')].filter(visible).length,
    visibleUnits:[...s.querySelectorAll('.diagram-unit')].filter(visible).length,
    allUnits:s.querySelectorAll('.diagram-unit').length,
    blockedFlow:[...s.querySelectorAll('.blocked-link,.blocked-cross')].some(e=>e.hasAttribute('data-flow')),
    bandwidth:[...s.querySelectorAll('.bandwidth-measurement')].map(g=>({count:Number(g.dataset.functionCount),value:Number(g.dataset.mbps),width:Number(g.querySelector('rect').getAttribute('width'))})),
    points:s.querySelectorAll('.topic-points li').length,bad
   };
  });
  assert(result.white&&result.scenes===step+1&&result.visibleUnits===[4,8,11,15][step]&&result.allUnits===15&&!result.blockedFlow&&result.points===0&&!result.bad.length,{kind:'layout',width,step,...result});
  assert(result.bandwidth.length===2&&result.bandwidth[0].count===1&&result.bandwidth[0].value===538&&result.bandwidth[1].count===20&&result.bandwidth[1].value===28.7&&result.bandwidth.every(b=>Math.abs(b.width-b.value*320/538)<0.00001),{kind:'source-bandwidth-scale',width,step,bandwidth:result.bandwidth});
  states.push({width,height,step,...result});
  await page.locator('#topic-10').screenshot({path:path.join(out,`${width}x${height}-step-${step}.png`)});
 }
}
await page.setViewportSize({width:1280,height:768});await page.emulateMedia({reducedMotion:'no-preference'});await page.goto(url);await ready();
for(let step=0;step<4;step++){
 await page.evaluate(step=>deck.slide(12,0,step-1),step);await page.waitForTimeout(800);
 const first=await page.locator('#topic-10').evaluate(s=>({
  held:s.querySelectorAll('.hold-active').length,packets:s.querySelectorAll('.motion-packet').length,running:s.getAnimations({subtree:true}).filter(a=>a.playState==='running').length,
  hidden:s.querySelectorAll('.fragment:not(.visible) .motion-packet').length,
  positions:[...s.querySelectorAll('.motion-packet')].map(e=>[e.getAttribute('cx'),e.getAttribute('cy'),e.getAttribute('opacity')]),
  opacity:[...s.querySelectorAll('.hold-active')].map(e=>getComputedStyle(e).strokeOpacity),
  widths:[...s.querySelectorAll('.bandwidth-bar')].map(e=>e.getAttribute('width'))
 }));
 await page.waitForTimeout(350);
 const second=await page.locator('#topic-10').evaluate(s=>({
  positions:[...s.querySelectorAll('.motion-packet')].map(e=>[e.getAttribute('cx'),e.getAttribute('cy'),e.getAttribute('opacity')]),
  opacity:[...s.querySelectorAll('.hold-active')].map(e=>getComputedStyle(e).strokeOpacity),
  widths:[...s.querySelectorAll('.bandwidth-bar')].map(e=>e.getAttribute('width'))
 }));
 const changed=JSON.stringify(first.opacity)!==JSON.stringify(second.opacity),moved=JSON.stringify(first.positions)!==JSON.stringify(second.positions),fixed=JSON.stringify(first.widths)===JSON.stringify(second.widths);
 const row={step,held:first.held,packets:first.packets,running:first.running,hidden:first.hidden,changed,moved,fixed};motion.push(row);
 assert(row.held===[2,1,1,3][step]&&row.packets===[0,3,2,2][step]&&row.running>0&&!row.hidden&&changed&&(!row.packets||moved)&&fixed,{kind:'animation',...row});
}
const script=fs.readFileSync(path.join(root,'slides','10-technical-limitations','script.md'),'utf8');
const speech=script.split('### Speaker Script')[1].split(/\n### /)[0].trim();
const notes=await page.locator('#topic-10 aside.notes').textContent();
assert(notes.trim().split(/\s+/).join(' ')===speech.split(/\s+/).join(' ')&&speech.split(/\n\s*\n/).length===4,{kind:'speaker-notes'});
await page.emulateMedia({reducedMotion:'reduce'});await page.waitForTimeout(80);
assert(await page.locator('#topic-10 .hold-active,#topic-10 .motion-packet').count()===0,{kind:'reduced-motion'});
await page.locator('#topic-10 .topic-visual').screenshot({path:path.join(root,'slides','10-technical-limitations','assets','diagram-on-slide.png')});
await page.goto(url+'?print-pdf');await ready();await page.waitForFunction(()=>document.querySelectorAll('.pdf-page').length===22);
await page.pdf({path:path.join(root,'serverless-computing.pdf'),printBackground:true,preferCSSPageSize:true});
await browser.close();
fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify({states,motion,failures},null,2));
console.log(JSON.stringify({states:states.length,motion,failures}));
if(failures.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1)});
})();
