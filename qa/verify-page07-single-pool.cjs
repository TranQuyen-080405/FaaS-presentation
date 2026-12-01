(function verifySinglePool(){
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{
const root=process.argv[2],out=path.join(root,'qa','page07-single-pool');fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({channel:'msedge',headless:true}),p=await b.newPage({viewport:{width:1280,height:768},reducedMotion:'no-preference'});
const url=pathToFileURL(path.join(root,'index.html')).href;
async function ready(){await p.waitForFunction(()=>window.deck?.isReady());await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));await Promise.all([...document.querySelectorAll('svg image')].map(e=>new Promise(r=>{const i=new Image();i.onload=r;i.onerror=r;i.src=e.href.baseVal})));});}
async function state(){return await p.locator('#topic-05').evaluate(s=>{
const pool=s.querySelector('.provider-pool'),r=pool.getBoundingClientRect(),slide=s.getBoundingClientRect();
return {pools:s.querySelectorAll('.provider-pool').length,width:r.width,height:r.height,center:r.x+r.width/2,slideCenter:slide.x+slide.width/2,
 extra:[...s.querySelectorAll('.capacity-extra .sandbox-tile')].map(e=>Number(getComputedStyle(e).opacity)),
 status:[...s.querySelectorAll('.pool-status span')].filter(e=>getComputedStyle(e).display!=='none').map(e=>e.textContent),
 fragments:s.querySelectorAll('.fragment').length,
 tilesInside:[...s.querySelectorAll('.sandbox-tile')].filter(e=>Number(getComputedStyle(e).opacity)>.01).every(e=>{const b=e.getBoundingClientRect();return b.left>=r.left&&b.right<=r.right&&b.top>=r.top&&b.bottom<=r.bottom;})};});}
await p.goto(url);await ready();await p.evaluate(()=>deck.slide(6,0,-1));await p.waitForTimeout(950);
const initial=await state();await p.locator('#topic-05').screenshot({path:path.join(out,'initial.png')});
await p.keyboard.press('ArrowRight');await p.waitForTimeout(170);const growing=await state();await p.waitForTimeout(900);
const expanded=await state();await p.locator('#topic-05').screenshot({path:path.join(out,'expanded.png')});
await p.keyboard.press('ArrowRight');await p.waitForTimeout(170);const shrinking=await state();await p.waitForTimeout(900);
const reclaimed=await state();await p.locator('#topic-05').screenshot({path:path.join(out,'reclaimed.png')});
const good=initial.width===560&&initial.height===160&&initial.extra.every(x=>x===0)&&expanded.width===760&&expanded.height===300&&expanded.extra.every(x=>x===1)&&reclaimed.width===560&&reclaimed.height===264&&reclaimed.extra.every(x=>Math.abs(x-.4)<.001)&&expanded.status[0]==='Tạo thêm'&&reclaimed.status[0]==='Thu hồi'&&growing.width>560&&growing.width<760&&shrinking.width>560&&shrinking.width<760&&[initial,expanded,reclaimed].every(x=>x.pools===1&&x.fragments===2&&Math.abs(x.center-x.slideCenter)<1&&x.tilesInside);
if(!good)throw Error(JSON.stringify({initial,growing,expanded,shrinking,reclaimed}));
await p.keyboard.press('ArrowLeft');await p.waitForTimeout(950);const restored=await state();if(restored.width!==760||!restored.extra.every(x=>x===1))throw Error('Back navigation failed');
await p.emulateMedia({reducedMotion:'reduce'});await p.keyboard.press('ArrowRight');await p.waitForTimeout(40);const reduced=await state();if(reduced.width!==560||!reduced.extra.every(x=>Math.abs(x-.4)<.001))throw Error('Reduced motion state failed');
await p.locator('#topic-05 .topic-visual').screenshot({path:path.join(root,'slides','05-isolation-autoscaling','assets','autoscaling-pool.png')});
await p.goto(url+'?print-pdf');await ready();await p.waitForFunction(()=>document.querySelectorAll('.pdf-page').length===28);
await p.pdf({path:path.join(root,'serverless-computing.pdf'),printBackground:true,preferCSSPageSize:true});
await b.close();fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify({initial,growing,expanded,shrinking,reclaimed,restored,reduced},null,2));console.log(JSON.stringify({initial,expanded,reclaimed,animation:true,back:true,reducedMotion:true}));
})().catch(e=>{console.error(e);process.exit(1)});
})();
