(function finalMotionCheck(){
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{
 const root=process.argv[2],dir=path.join(root,'qa','animation-v2'),url=pathToFileURL(path.join(root,'index.html')).href;
 const browser=await chromium.launch({channel:'msedge',headless:true});
 const page=await browser.newPage({viewport:{width:1280,height:768},reducedMotion:'no-preference'});
 await page.goto(url);await page.waitForFunction(()=>window.deck?.isReady());
 await page.evaluate(()=>deck.slide(1,0,-1));await page.waitForTimeout(700);
 const hidden=await page.evaluate(()=>{const e=deck.getCurrentSlide().querySelector('.diagram-unit[data-step="1"]');return{opacity:+getComputedStyle(e).opacity,visibility:getComputedStyle(e).visibility}});
 await page.keyboard.press('ArrowRight');await page.waitForTimeout(130);
 const entering=await page.evaluate(()=>{const e=deck.getCurrentSlide().querySelector('.diagram-unit[data-step="1"]');return{opacity:+getComputedStyle(e).opacity,transform:getComputedStyle(e).transform}});
 await page.waitForTimeout(400);
 const entered=await page.evaluate(()=>+getComputedStyle(deck.getCurrentSlide().querySelector('.diagram-unit[data-step="1"]')).opacity);
 if(!(hidden.opacity===0&&entering.opacity>0&&entering.opacity<1&&entered===1))throw Error('Reveal transition did not interpolate correctly: '+JSON.stringify({hidden,entering,entered}));
 await page.evaluate(()=>deck.slide(7,0,1));await page.waitForTimeout(1100);
 const reuse=await page.evaluate(()=>document.querySelectorAll('section.present .motion-packet').length);
 await page.evaluate(()=>deck.slide(7,0,2));await page.waitForTimeout(700);
 const tradeoff=await page.evaluate(()=>{
  const s=deck.getCurrentSlide();return{dots:s.querySelectorAll('.motion-packet').length,held:s.querySelectorAll('.hold-active').length,running:s.getAnimations({subtree:true}).filter(a=>a.playState==='running').length,oldDots:document.querySelectorAll('section:not(.present) .motion-packet').length};
 });
 if(!(reuse>0&&tradeoff.dots===0&&tradeoff.held===2&&tradeoff.running>=2&&tradeoff.oldDots===0))throw Error('Lifecycle animation mismatch');
 await page.emulateMedia({reducedMotion:'reduce'});
 for(const[width,height]of[[1280,720],[1920,1080]]){
  await page.setViewportSize({width,height:height+48});
  for(let k=0;k<4;k++){
   await page.evaluate(k=>deck.slide(7,0,k-1),k);await page.waitForTimeout(25);
   await page.locator('section.deck-slide.present').screenshot({path:path.join(dir,`${width}x${height}`,`slide-08-step-${String(k).padStart(2,'0')}.png`)});
  }
 }
 await page.goto(url+'?print-pdf');await page.waitForFunction(()=>document.querySelectorAll('.pdf-page').length===25);
 await page.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.querySelectorAll('svg image')].map(e=>new Promise(resolve=>{const i=new Image();i.onload=resolve;i.onerror=resolve;i.src=e.href.baseVal})))});
 await page.pdf({path:path.join(root,'serverless-computing.pdf'),printBackground:true,preferCSSPageSize:true});
 const reportFile=path.join(dir,'checks.json'),report=JSON.parse(fs.readFileSync(reportFile,'utf8'));
 const lifecycle=report.motion.find(x=>x.slide===8);Object.assign(lifecycle,{held:2,running:tradeoff.running,dots:0,moved:false,oldDots:0,oldHolds:0});
 report.entryTransition={hidden,entering,entered};report.lifecycle={reuse,tradeoff};
 fs.writeFileSync(reportFile,JSON.stringify(report,null,2));
 console.log(JSON.stringify({entryTransition:report.entryTransition,lifecycle:report.lifecycle,failures:report.failures.length}));
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
})();
