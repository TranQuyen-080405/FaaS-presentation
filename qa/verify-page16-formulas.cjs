(function checkEconomicFormulas(){
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const root=process.argv[2],out=path.join(root,'qa','page16-formulas');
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
for(const [width,height]of[[1280,720],[1920,1080]]){
 await page.setViewportSize({width,height:height+48});await page.goto(url);await ready();
 for(let step=0;step<4;step++){
  await page.evaluate(step=>deck.slide(15,0,step-1),step);await page.waitForTimeout(30);
  const result=await page.locator('#topic-13').evaluate(s=>{
   const visible=e=>!e.closest('.fragment:not(.visible)');
   const bad=[];
   const panels=[...s.querySelectorAll('.formula-panel')].filter(visible);
   for(const p of panels){
    const b=p.getBoundingClientRect();
    for(const m of p.querySelectorAll('math')){
     const r=m.getBoundingClientRect();
     if(r.left<b.left+3||r.right>b.right-3||r.top<b.top||r.bottom>b.bottom)bad.push({kind:'math-outside-panel',text:m.textContent,math:r,panel:b});
    }
   }
   const signs=panels.map(p=>p.querySelector('.formula-equals').getBoundingClientRect().x);
   const f=s.querySelector('mfrac'),n=f.firstElementChild.getBoundingClientRect(),d=f.lastElementChild.getBoundingClientRect();
   return {bad,visibleRows:[...s.querySelectorAll('.economic-row')].filter(visible).length,subscripts:s.querySelectorAll('msub').length,fractions:s.querySelectorAll('mfrac').length,numeratorAbove:n.bottom<d.top,signs,namespace:f.namespaceURI,formulas:[...s.querySelectorAll('[data-equation]')].map(e=>e.dataset.equation)};
  });
  assert(!result.bad.length&&result.visibleRows===[1,2,3,3][step]&&result.subscripts===5&&result.fractions===1&&result.numeratorAbove&&Math.max(...result.signs)-Math.min(...result.signs)<1,{kind:'layout',width,step,...result});
  states.push({width,step,...result});
  await page.locator('#topic-13').screenshot({path:path.join(out,`${width}x${height}-step-${step}.png`)});
 }
}
await page.setViewportSize({width:1280,height:768});
await page.emulateMedia({reducedMotion:'no-preference'});await page.goto(url);await ready();
for(let step=0;step<4;step++){
 await page.evaluate(step=>deck.slide(15,0,step-1),step);await page.waitForTimeout(650);
 const initial=await page.locator('#topic-13').evaluate(s=>({held:s.querySelectorAll('.hold-active').length,running:s.getAnimations({subtree:true}).filter(a=>a.playState==='running').length,borders:[...s.querySelectorAll('.hold-active')].map(e=>getComputedStyle(e).borderColor)}));
 await page.waitForTimeout(320);
 const borders=await page.locator('#topic-13 .hold-active').evaluateAll(es=>es.map(e=>getComputedStyle(e).borderColor));
 const changed=JSON.stringify(initial.borders)!==JSON.stringify(borders);
 motion.push({step,...initial,changed});
 assert(initial.held===[2,2,2,6][step]&&initial.running>0&&changed,{kind:'sustained-highlight',step,...initial,changed});
}
await page.emulateMedia({reducedMotion:'reduce'});await page.waitForTimeout(75);
assert(await page.locator('#topic-13 .hold-active').count()===0,{kind:'reduced-motion'});
await page.locator('#topic-13 .topic-visual').screenshot({path:path.join(root,'slides','13-economic-model','assets','economic-formulas.png')});
await page.goto(url+'?print-pdf');await ready();await page.waitForFunction(()=>document.querySelectorAll('.pdf-page').length===28);
await page.pdf({path:path.join(root,'serverless-computing.pdf'),printBackground:true,preferCSSPageSize:true});
await browser.close();
fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify({states,motion,failures},null,2));
console.log(JSON.stringify({states:states.length,motion,failures}));
if(failures.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1)});
})();
