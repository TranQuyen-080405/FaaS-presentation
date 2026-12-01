(function qaProgram(){
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const root=process.argv[2],out=path.join(root,'qa','content-transfer');
fs.mkdirSync(out,{recursive:true});
const manifest=JSON.parse(fs.readFileSync(path.join(root,'slides','manifest.json'),'utf8'));
const data=JSON.parse(fs.readFileSync(path.join(root,'..','docs','presentation-content','_work','build-input.json'),'utf8'));
const failures=[],pageErrors=[],failedRequests=[],snapshots=[];
const changedSlides=new Set((process.argv.find(v=>v.startsWith('--changed='))?.slice(10)||'').split(',').filter(Boolean).map(Number));
(async()=>{
 const browser=await chromium.launch({channel:'msedge',headless:true});
 const context=await browser.newContext({reducedMotion:'reduce'});
 const page=await context.newPage();
 page.on('pageerror',e=>pageErrors.push(String(e)));
 page.on('requestfailed',r=>failedRequests.push({url:r.url(),error:r.failure()?.errorText}));
 const fileUrl=pathToFileURL(path.join(root,'index.html')).href;
 for(const [width,height] of [[1280,720],[1920,1080]]){
  await page.setViewportSize({width,height:height+48});
  await page.goto(fileUrl);
  await page.waitForFunction(()=>window.deck?.isReady());
  await page.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))});
  const dir=path.join(out,`${width}x${height}`);fs.mkdirSync(dir,{recursive:true});
  for(let i=0;i<manifest.length;i++){
   const stageCount=i===0?1:4;
   for(let k=0;k<stageCount;k++){
    const stage=k-1;
    await page.evaluate(([i,stage])=>window.deck.slide(i,0,stage),[i,stage]);
    await page.waitForTimeout(25);
    const issues=await page.evaluate(()=>{
     const slide=window.deck.getCurrentSlide(),rect=slide.getBoundingClientRect(),scale=rect.width/1280,bad=[];
     const inside=(a,b)=>a.left>=b.left-1&&a.top>=b.top-1&&a.right<=b.right+1&&a.bottom<=b.bottom+1;
     const isVisible=el=>!el.closest('.fragment:not(.visible)')&&getComputedStyle(el).visibility!=='hidden';
     for(const el of slide.querySelectorAll('h1,.lede,.topic-points li,.slide-footer')){
      if(!isVisible(el))continue;
      const b=el.getBoundingClientRect();
      if(!inside(b,rect))bad.push({kind:'outside-slide',text:el.textContent.slice(0,100)});
      if(el.matches('li')&&el.scrollHeight>el.clientHeight+2)bad.push({kind:'point-overflow',text:el.textContent,clientHeight:el.clientHeight,scrollHeight:el.scrollHeight});
      if(el.matches('h1')&&slide.dataset.cover!=='true'&&b.bottom>(rect.top+136*scale))bad.push({kind:'title-overflow',text:el.textContent});
     }
     const texts=[...slide.querySelectorAll('svg text')].filter(isVisible);
     for(const t of texts){
      const b=t.getBoundingClientRect();if(b.width&&!inside(b,rect))bad.push({kind:'svg-text-outside',text:t.textContent});
     }
     for(let a=0;a<texts.length;a++)for(let b=a+1;b<texts.length;b++){
      const x=texts[a].getBoundingClientRect(),y=texts[b].getBoundingClientRect();
      const w=Math.min(x.right,y.right)-Math.max(x.left,y.left),h=Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top);
      if(w>3*scale&&h>3*scale)bad.push({kind:'svg-text-overlap',a:texts[a].textContent,b:texts[b].textContent});
     }
     for(const im of slide.querySelectorAll('img'))if(!im.complete||!im.naturalWidth)bad.push({kind:'broken-image',src:im.getAttribute('src')});
     return {id:slide.id,bad,visible:slide.querySelectorAll('.fragment.visible').length,fragments:slide.querySelectorAll('.fragment').length};
    });
    if(issues.bad.length)failures.push({width,height,slide:i+1,stage,...issues});
    const name=`slide-${String(i+1).padStart(2,'0')}-step-${String(k).padStart(2,'0')}.png`;
    if(!process.argv.includes('--quick')||changedSlides.has(i)) await page.locator('section.deck-slide.present').screenshot({path:path.join(dir,name)});
    snapshots.push({width,height,slide:i+1,step:k,path:path.join(dir,name)});
   }
  }
 }
 const noteMatches=await page.evaluate(expected=>expected.map((t,i)=>{
  const ps=[...document.querySelectorAll('section.deck-slide')][i+1].querySelectorAll('aside.notes p');
  return {section:t.id,match:[...ps].map(p=>p.textContent).join('\n\n')===t.script};
 }),data.topics);
 for(const m of noteMatches)if(!m.match)failures.push({kind:'notes-mismatch',section:m.section});
 await page.keyboard.press('Home');await page.waitForTimeout(30);
 const home=await page.evaluate(()=>deck.getIndices().h===0);
 await page.keyboard.press('ArrowRight');await page.waitForTimeout(30);
 const nextSlide=await page.evaluate(()=>deck.getIndices().h===1);
 await page.keyboard.press('ArrowRight');await page.waitForTimeout(30);
 const reveal=await page.evaluate(()=>deck.getIndices().f===0);
 await page.keyboard.press('ArrowLeft');await page.waitForTimeout(30);
 const back=await page.evaluate(()=>deck.getIndices().h===1&&deck.getIndices().f===-1);
 await page.keyboard.press('n');await page.waitForTimeout(30);
 const notes=await page.evaluate(()=>!document.getElementById('notes-panel').hidden&&document.querySelectorAll('#notes-content p').length>0);
 await page.keyboard.press('n');await page.keyboard.press('End');await page.waitForTimeout(30);
 const end=await page.evaluate(()=>deck.getIndices().h===24);
 const controls={home,nextSlide,reveal,back,notes,end};
 for(const [key,value]of Object.entries(controls))if(!value)failures.push({kind:'control',key});
 await page.goto(fileUrl+'?print-pdf');
 await page.waitForFunction(()=>document.querySelectorAll('.pdf-page').length===25);
 await page.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))});
 await page.pdf({path:path.join(root,'serverless-computing.pdf'),printBackground:true,preferCSSPageSize:true});
 const results={slides:manifest.length,screenshots:snapshots.length,noteMatches,controls,failures,pageErrors,failedRequests,snapshots};
 fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify(results,null,2));
 console.log(JSON.stringify({slides:manifest.length,screenshots:snapshots.length,failures:failures.length,pageErrors,failedRequests,controls,examples:failures.slice(0,12)}));
 await browser.close();
 if(failures.length||pageErrors.length||failedRequests.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1)});
})();
