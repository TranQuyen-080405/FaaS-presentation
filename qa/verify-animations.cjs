(function verifyAnimations(){
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const root=process.argv[2],out=path.join(root,'qa','animation-v2');
fs.mkdirSync(out,{recursive:true});
const order=JSON.parse(fs.readFileSync(path.join(root,'slides','manifest.json'),'utf8'));
const diagramOnly=new Set(['10-technical-limitations','09-architectural-trade-offs','12-distributed-benchmark','01-serverless-abstraction','03-execution-flow','04-request-serving-architectures','06-concurrency-model','08-service-model-comparison','15-billable-resource-inflation']);
const newPart3=new Set(JSON.parse(fs.readFileSync(path.join(root,'qa/part3-import/logical-slide-map.json'),'utf8')).map(r=>r.folder));
const expected=order.map(folder=>{
 const s=fs.readFileSync(path.join(root,'slides',folder,'script.md'),'utf8');
 const match=s.match(/^### Speaker Script\s*\n([\s\S]*?)(?=^### |$)/m);
 // Match the next heading only at the start of a line, rather than a paragraph end.
 const speech=s.split('### Speaker Script')[1].split(/\n### /)[0].trim();
 const divider=/^\d{2}-part-0[123]-overview$/.test(folder);
 const intro=folder==='00-introduction';
 const merged=folder==='13-economic-model';
 const billingMerged=folder==='16-invocation-fee-rounding';
 const plan=JSON.parse(fs.readFileSync(path.join(root,'slides',folder,'animation.json'),'utf8'));
 const covered=[...new Set(plan.flatMap(p=>p.paragraphs))].sort((a,b)=>a-b);
 return {folder,speech,divider,points:['00-roadmap','40-end'].includes(folder)||newPart3.has(folder)||billingMerged||merged?0:intro||divider||diagramOnly.has(folder)?0:2,paragraphCount:covered.length,stageCount:plan.length,coverage:covered,paragraphs:speech.split(/\n\s*\n/),meaning:s.includes('### Ý nghĩa và mạch lập luận')};
});
const failures=[],errors=[],requests=[],snapshots=[],motion=[];
(async()=>{
 const browser=await chromium.launch({channel:'msedge',headless:true});
 const context=await browser.newContext({reducedMotion:'reduce'});
 const page=await context.newPage();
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
 for(const [width,height]of[[1280,720],[1920,1080]]){
  await page.setViewportSize({width,height:height+48});await page.goto(url);await ready();
  const dir=path.join(out,`${width}x${height}`);fs.mkdirSync(dir,{recursive:true});
  for(let i=0;i<order.length;i++){
   const stages=expected[i].stageCount;
   for(let k=0;k<stages;k++){
    await page.evaluate(([i,k])=>deck.slide(i,0,k-1),[i,k]);await page.waitForTimeout(20);
    const result=await page.evaluate(()=>{
     const s=deck.getCurrentSlide(),r=s.getBoundingClientRect(),scale=r.width/1280,bad=[];
     const visible=e=>!e.closest('.fragment:not(.visible)')&&getComputedStyle(e).visibility==='visible'&&Number(getComputedStyle(e).opacity)>0;
     const inside=b=>b.left>=r.left-1&&b.top>=r.top-1&&b.right<=r.right+1&&b.bottom<=r.bottom+1;
     for(const e of s.querySelectorAll('h1,.lede,.part-label,.part-subtitle,.topic-points li,.slide-footer p,.page-number')){
      if(!visible(e))continue;
      const b=e.getBoundingClientRect();
      if(!inside(b))bad.push({kind:'outside-slide',text:e.textContent.slice(0,120)});
      if(e.matches('li')&&e.scrollHeight>e.clientHeight+2)bad.push({kind:'point-overflow',text:e.textContent});
      if(e.matches('.slide-footer p')&&b.bottom>r.top+700*scale)bad.push({kind:'footer-overflow',text:e.textContent});
     }
     const texts=[...s.querySelectorAll('svg text')].filter(visible);
     for(const t of texts){const b=t.getBoundingClientRect();if(b.width&&!inside(b))bad.push({kind:'svg-text-outside',text:t.textContent})}
     for(let a=0;a<texts.length;a++)for(let b=a+1;b<texts.length;b++){
      const x=texts[a].getBoundingClientRect(),y=texts[b].getBoundingClientRect();
      if(Math.min(x.right,y.right)-Math.max(x.left,y.left)>3*scale&&Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top)>3*scale)bad.push({kind:'text-overlap',a:texts[a].textContent,b:texts[b].textContent});
     }
     return {number:s.querySelector('.page-number').textContent.trim(),toolbar:document.querySelector('#step-status').textContent,id:s.id,bad,points:s.querySelectorAll('.topic-points li').length,visible:s.querySelectorAll('.fragment.visible').length,fragments:s.querySelectorAll('.fragment').length};
    });
    if(result.number!==String(i+1).padStart(2,'0')+' / '+String(order.length).padStart(2,'0')||!result.toolbar.startsWith('Slide '+(i+1)+' / '+order.length))failures.push({kind:'logical-pagination',slide:i+1,stage:k,...result});
    if(result.bad.length)failures.push({width,slide:i+1,stage:k,...result});
    if(result.points!==expected[i].points)failures.push({kind:'point-count',slide:i+1,points:result.points});
    const file=path.join(dir,`slide-${String(i+1).padStart(2,'0')}-step-${String(k).padStart(2,'0')}.png`);
    await page.locator('section.deck-slide.present').screenshot({path:file});
    snapshots.push({width,height,slide:i+1,step:k,file});
   }
  }
 }
 const noteCheck=await page.evaluate(expected=>expected.map((e,i)=>({
  folder:e.folder,match:[...document.querySelectorAll('section.deck-slide')][i].querySelector('aside.notes').textContent.trim().split(/\s+/).join(' ')===e.speech.split(/\s+/).join(' ')
 })),expected);
 for(const n of noteCheck)if(!n.match)failures.push({kind:'speaker-notes',...n});
 for(const [i,e]of expected.entries()){
  if(e.coverage.some((n,k)=>n!==k+1))failures.push({kind:'incomplete-note-coverage',slide:i+1});
  if(!e.meaning)failures.push({kind:'meaning-missing',slide:i+1});
  if(e.paragraphs.length!==e.paragraphCount)failures.push({kind:'speech-paragraphs',slide:i+1,count:e.paragraphs.length});
 }
 await page.emulateMedia({reducedMotion:'no-preference'});
 await page.goto(url);await ready();
 for(let i=1;i<order.length;i++){
  await page.evaluate(([i,f])=>deck.slide(i,0,f),[i,expected[i].stageCount-2]);
  await page.waitForTimeout(1050);
  const first=await page.evaluate(()=>{
   const s=deck.getCurrentSlide();
   return {id:s.id,held:s.querySelectorAll('.hold-active').length,running:s.getAnimations({subtree:true}).filter(a=>a.playState==='running').length,dots:[...s.querySelectorAll('.motion-packet')].map(x=>[x.getAttribute('cx'),x.getAttribute('cy'),x.getAttribute('opacity')]),geometry:[...s.querySelectorAll('[data-source-drawing]')].map(x=>x.getAttribute('d'))};
  });
  await page.waitForTimeout(380);
  const second=await page.evaluate(()=>{
   const s=deck.getCurrentSlide();
   return {dots:[...s.querySelectorAll('.motion-packet')].map(x=>[x.getAttribute('cx'),x.getAttribute('cy'),x.getAttribute('opacity')]),geometry:[...s.querySelectorAll('[data-source-drawing]')].map(x=>x.getAttribute('d')),oldDots:[...document.querySelectorAll('section.deck-slide:not(.present) .motion-packet')].length,oldHolds:[...document.querySelectorAll('section.deck-slide:not(.present) .hold-active')].length};
  });
  const row={slide:i+1,id:first.id,held:first.held,running:first.running,dots:first.dots.length,moved:JSON.stringify(first.dots)!==JSON.stringify(second.dots),stableGeometry:JSON.stringify(first.geometry)===JSON.stringify(second.geometry),oldDots:second.oldDots,oldHolds:second.oldHolds};
  motion.push(row);
  if(!row.held&&!row.dots)failures.push({kind:'no-sustained-cue',...row});
  if(row.dots&&!row.moved)failures.push({kind:'stationary-flow',...row});
  if(!row.stableGeometry||row.oldDots||row.oldHolds)failures.push({kind:'motion-cleanup-or-data',...row});
 }
 // Changing the preference must remove running packets and hold effects.
 await page.emulateMedia({reducedMotion:'reduce'});await page.waitForTimeout(100);
 const reduced=await page.evaluate(()=>({dots:document.querySelectorAll('.motion-packet').length,held:document.querySelectorAll('.hold-active').length,enabled:document.documentElement.classList.contains('motion-enabled')}));
 if(reduced.dots||reduced.held||reduced.enabled)failures.push({kind:'reduced-motion',...reduced});
 await page.emulateMedia({reducedMotion:'no-preference'});
 await page.evaluate(i=>deck.slide(i,0,2),order.indexOf('03-execution-flow'));await page.waitForTimeout(100);
 const visibility=await page.evaluate(()=>{
  Object.defineProperty(document,'hidden',{configurable:true,get:()=>true});document.dispatchEvent(new Event('visibilitychange'));
  const stopped=document.querySelectorAll('.motion-packet,.hold-active').length===0;
  delete document.hidden;document.dispatchEvent(new Event('visibilitychange'));
  return {stopped,resumed:document.querySelectorAll('.motion-packet,.hold-active').length>0};
 });
 if(!visibility.stopped||!visibility.resumed)failures.push({kind:'visibility-handler',...visibility});
 await page.keyboard.press('Home');await page.waitForTimeout(50);
 const home=await page.evaluate(()=>deck.getIndices().h===0);
 await page.keyboard.press('ArrowRight');await page.waitForTimeout(50);
 const roadmap=await page.evaluate(()=>deck.getCurrentSlide().id==='roadmap');
 if(!roadmap)failures.push({kind:'control',key:'roadmap'});
 await page.keyboard.press('ArrowRight');await page.waitForTimeout(50);
 const opener=await page.evaluate(()=>deck.getCurrentSlide().id==='part-01'&&deck.getCurrentSlide().querySelectorAll('.fragment').length===0);
 await page.keyboard.press('ArrowRight');await page.waitForTimeout(50);
 const contentEntry=await page.evaluate(()=>deck.getCurrentSlide().id==='topic-01'&&deck.getIndices().f===-1);
 await page.keyboard.press('ArrowRight');await page.waitForTimeout(50);
 const reveal=await page.evaluate(()=>deck.getCurrentSlide().id==='topic-01'&&deck.getIndices().f===0);
 await page.keyboard.press('ArrowLeft');await page.waitForTimeout(50);
 const back=await page.evaluate(()=>deck.getIndices().f===-1);
 await page.keyboard.press('n');await page.waitForTimeout(100);
 const notes=await page.evaluate(()=>!document.getElementById('notes-panel').hidden&&document.querySelectorAll('#notes-content p').length===4);
 await page.keyboard.press('n');
 await page.keyboard.press('End');await page.waitForTimeout(50);
 const end=await page.evaluate(n=>deck.getIndices().h===n-1,order.length);
 const controls={home,opener,contentEntry,reveal,back,notes,end};
 for(const[key,ok]of Object.entries(controls))if(!ok)failures.push({kind:'control',key});
 await page.goto(url+'?print-pdf');await ready();
 await page.waitForFunction(n=>document.querySelectorAll('.pdf-page').length===n,order.length);
 const printMotion=await page.evaluate(()=>document.querySelectorAll('.motion-packet,.hold-active').length);
 if(printMotion)failures.push({kind:'print-motion',count:printMotion});
 await page.pdf({path:path.join(root,'serverless-computing.pdf'),printBackground:true,preferCSSPageSize:true});
 const result={slides:order.length,states:snapshots.length,failures,errors,requests,controls,reduced,visibility,printMotion,noteCheck,motion,snapshots};
 fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify(result,null,2));
 console.log(JSON.stringify({slides:order.length,states:snapshots.length,failures:failures.length,examples:failures.slice(0,12),errors,requests,motion,reduced,visibility,controls}));
 await browser.close();
 if(failures.length||errors.length||requests.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1)});
})();
