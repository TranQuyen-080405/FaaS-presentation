(function updateTitleExport(){
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{
 const root=process.argv[2],out=path.join(root,'qa','title-concept');fs.mkdirSync(out,{recursive:true});
 const browser=await chromium.launch({channel:'msedge',headless:true});
 const page=await browser.newPage({viewport:{width:1280,height:768},reducedMotion:'reduce'});
 const url=pathToFileURL(path.join(root,'index.html')).href;
 const ready=async()=>{
  await page.waitForFunction(()=>window.deck?.isReady());
  await page.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));await Promise.all([...document.querySelectorAll('svg image')].map(e=>new Promise(resolve=>{const i=new Image();i.onload=resolve;i.onerror=resolve;i.src=e.href.baseVal})))});
 };
 await page.goto(url);await ready();await page.evaluate(()=>deck.slide(0,0,-1));
 const result=await page.locator('#introduction h1').evaluate(h=>({
  browserTitle:document.title,
  title:h.innerText.replace(/\s+/g,' ').trim(),
  bold:h.querySelector('strong').textContent,
  boldWeight:Number(getComputedStyle(h.querySelector('strong')).fontWeight),
  titleWeight:Number(getComputedStyle(h).fontWeight),
  fits:h.scrollWidth<=h.clientWidth
 }));
 if(result.browserTitle!=='Serverless Functions: From Concept to Reality'||result.title!==result.browserTitle||result.bold!=='Concept'||result.boldWeight<=result.titleWeight||!result.fits)throw new Error(JSON.stringify(result));
 await page.locator('#introduction').screenshot({path:path.join(out,'cover.png')});
 await page.goto(url+'?print-pdf');await ready();
 await page.waitForFunction(()=>document.querySelectorAll('.pdf-page').length===28);
 await page.pdf({path:path.join(root,'serverless-computing.pdf'),printBackground:true,preferCSSPageSize:true});
 await browser.close();
 console.log(JSON.stringify({...result,pdfPages:28}));
})().catch(e=>{console.error(e);process.exit(1)});
})();
