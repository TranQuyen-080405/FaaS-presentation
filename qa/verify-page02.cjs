(function verifyPageTwo(){
const fs = require('fs'), path = require('path'), {pathToFileURL} = require('url');
const {chromium} = require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const sharp = require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp');
const root = process.argv[2], out = path.join(root,'qa','page02-reference');
fs.mkdirSync(out,{recursive:true});
const failures=[], errors=[], requests=[], states=[], motion=[];
function check(ok, detail){if(!ok)failures.push(detail)}
(async()=>{
const browser=await chromium.launch({channel:'msedge',headless:true});
const page=await browser.newPage({viewport:{width:1280,height:768},reducedMotion:'reduce'});
page.on('pageerror',e=>errors.push(String(e)));
page.on('requestfailed',r=>requests.push({url:r.url(),error:r.failure()?.errorText}));
const url=pathToFileURL(path.join(root,'index.html')).href;
const ready=async()=>{
 await page.waitForFunction(()=>window.deck?.isReady());
 await page.evaluate(async()=>{
  await document.fonts.ready;
  await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));
  await Promise.all([...document.querySelectorAll('svg image')].map(e=>new Promise(resolve=>{const i=new Image();i.onload=resolve;i.onerror=resolve;i.src=e.href.baseVal})));
 });
};
for(const [width,height] of [[1280,720],[1920,1080]]){
 await page.setViewportSize({width,height:height+48});await page.goto(url);await ready();
 for(let step=0;step<4;step++){
  await page.evaluate(step=>deck.slide([...document.querySelectorAll('section.deck-slide')].findIndex(s=>s.id==='topic-01'),0,step-1),step);await page.waitForTimeout(40);
  const state=await page.evaluate(()=>{
   const s=deck.getCurrentSlide(),bounds=s.getBoundingClientRect(),scale=bounds.width/1280;
   const visible=e=>!e.closest('.fragment:not(.visible)');
   const issues=[];
   const texts=[...s.querySelectorAll('svg text')].filter(visible);
   for(const t of texts){
    const b=t.getBoundingClientRect();
    if(b.left<bounds.left-1||b.top<bounds.top-1||b.right>bounds.right+1||b.bottom>bounds.bottom+1)issues.push({kind:'outside-slide',text:t.textContent});
    if(t.classList.contains('layer-node-label')){
     const cell=t.parentElement.querySelector('rect').getBoundingClientRect();
     if(b.left<cell.left+4*scale||b.right>cell.right-4*scale||b.top<cell.top||b.bottom>cell.bottom)issues.push({kind:'outside-cell',text:t.textContent,b,cell});
    }
   }
   for(let a=0;a<texts.length;a++)for(let b=a+1;b<texts.length;b++){
    const x=texts[a].getBoundingClientRect(),y=texts[b].getBoundingClientRect();
    if(Math.min(x.right,y.right)-Math.max(x.left,y.left)>2*scale&&Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top)>2*scale)issues.push({kind:'text-overlap',a:texts[a].textContent,b:texts[b].textContent});
   }
   return {
    id:s.id,bg:getComputedStyle(s).backgroundColor,innerBg:getComputedStyle(s.querySelector('.slide-inner')).backgroundColor,
    layers:[...s.querySelectorAll('.abstraction-layer')].map(g=>({heading:g.querySelector('.layer-heading').textContent,labels:[...g.querySelectorAll('.layer-node-label')].map(t=>t.textContent)})),
    visibleCells:[...s.querySelectorAll('.diagram-unit')].filter(visible).length,
    fragments:s.querySelectorAll('.fragment').length,
    visibleFragments:s.querySelectorAll('.fragment.visible').length,
    points:s.querySelectorAll('.topic-points li').length,
    issues
   };
  });
  states.push({width,height,step,...state});
  check(state.id==='topic-01',{kind:'wrong-page',state});
  check(state.bg==='rgb(255, 255, 255)'&&state.innerBg==='rgb(255, 255, 255)',{kind:'not-white',state});
  check(JSON.stringify(state.layers.map(l=>l.labels.length))==='[2,6,6,4]',{kind:'layer-cell-count',state});
  check(state.visibleCells===[2,8,14,18][step],{kind:'reveal-count',step,actual:state.visibleCells});
  check(state.points===0,{kind:'redundant-points'});
  failures.push(...state.issues.map(x=>({width,step,...x})));
  await page.locator('#topic-01').screenshot({path:path.join(out,`${width}x${height}-step-${step}.png`)});
 }
}
await page.emulateMedia({reducedMotion:'no-preference'});
await page.goto(url);await ready();
for(let step=0;step<4;step++){
 await page.evaluate(step=>deck.slide([...document.querySelectorAll('section.deck-slide')].findIndex(s=>s.id==='topic-01'),0,step-1),step);await page.waitForTimeout(650);
 const state=await page.evaluate(()=>{
  const s=deck.getCurrentSlide();
  return {held:s.querySelectorAll('.hold-active').length,running:s.getAnimations({subtree:true}).filter(a=>a.playState==='running').length,hiddenHeld:s.querySelectorAll('.fragment:not(.visible) .hold-active').length,emphasis:[...s.querySelectorAll('.is-emphasized')].map(e=>e.textContent),stroke:[...s.querySelectorAll('.hold-active')].map(e=>getComputedStyle(e).strokeOpacity)};
 });
 await page.waitForTimeout(450);
 const later=await page.evaluate(()=>[...deck.getCurrentSlide().querySelectorAll('.hold-active')].map(e=>getComputedStyle(e).strokeOpacity));
 const row={step,...state,strokeChanged:JSON.stringify(state.stroke)!==JSON.stringify(later)};motion.push(row);
 check(row.held===[2,6,6,10][step]&&row.running>0&&row.hiddenHeld===0&&row.strokeChanged,{kind:'sustained-animation',...row});
}
await page.evaluate(()=>deck.slide([...document.querySelectorAll('section.deck-slide')].findIndex(s=>s.id==='topic-02'),0,-1));await page.waitForTimeout(550);
check(await page.locator('#topic-01 .hold-active').count()===0,{kind:'animation-cleanup'});
await page.evaluate(()=>deck.slide([...document.querySelectorAll('section.deck-slide')].findIndex(s=>s.id==='topic-01'),0,-1));await page.waitForTimeout(600);
await page.evaluate(()=>deck.nextFragment());await page.waitForTimeout(125);
const mid=await page.locator('#topic-01 .diagram-unit[data-step="1"]').first().evaluate(e=>Number(getComputedStyle(e).opacity));
await page.waitForTimeout(300);
const end=await page.locator('#topic-01 .diagram-unit[data-step="1"]').first().evaluate(e=>Number(getComputedStyle(e).opacity));
check(mid>0&&mid<1&&end===1,{kind:'entry-transition',mid,end});
await page.emulateMedia({reducedMotion:'reduce'});await page.waitForTimeout(75);
check(await page.locator('#topic-01 .hold-active').count()===0,{kind:'reduced-motion'});
const notes=await page.locator('#topic-01 aside.notes').textContent();
const script=fs.readFileSync(path.join(root,'slides','01-serverless-abstraction','script.md'),'utf8');
const speech=script.split('### Speaker Script')[1].split(/\n### /)[0].trim();
check(notes.trim().split(/\s+/).join(' ')===speech.split(/\s+/).join(' '),{kind:'notes-sync'});
check(speech.split(/\n\s*\n/).length===4,{kind:'speech-paragraphs'});

await sharp(path.join(root,'slides','01-serverless-abstraction','assets','diagram-on-slide.svg')).png().toFile(path.join(root,'slides','01-serverless-abstraction','assets','diagram-on-slide.png'));
await page.goto(url+'?print-pdf');await ready();
await page.waitForFunction(()=>document.querySelectorAll('.pdf-page').length===28);
const printState=await page.evaluate(()=>({
 pages:document.querySelectorAll('.pdf-page').length,
 cells:[...document.querySelectorAll('#topic-01 .diagram-unit')].filter(e=>Number(getComputedStyle(e).opacity)===1).length,
 moving:document.querySelectorAll('.hold-active,.motion-packet').length
}));
check(printState.pages===28&&printState.cells===18&&printState.moving===0,{kind:'print-state',...printState});
await page.pdf({path:path.join(root,'serverless-computing.pdf'),printBackground:true,preferCSSPageSize:true});
await browser.close();
const result={states,motion,transition:{mid,end},printState,failures,errors,requests};
fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify(result,null,2));
console.log(JSON.stringify({screenshots:states.length,motion,transition:{mid,end},printState,failures,errors,requests}));
if(failures.length||errors.length||requests.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1)});
})();
