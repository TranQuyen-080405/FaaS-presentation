(function checkForwardBack(){
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{
const root=process.argv[2],out=path.join(root,'qa','forward-some-back');fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({channel:'msedge',headless:true}),p=await b.newPage({viewport:{width:1280,height:768},reducedMotion:'reduce'});
const url=pathToFileURL(path.join(root,'index.html')).href,states=[],motion=[];
async function ready(){await p.waitForFunction(()=>window.deck?.isReady());await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));await Promise.all([...document.querySelectorAll('svg image')].map(e=>new Promise(r=>{const i=new Image();i.onload=r;i.onerror=r;i.src=e.href.baseVal})));});}
for(const [width,height] of [[1280,720],[1920,1080]]){
 await p.setViewportSize({width,height:height+48});await p.goto(url);await ready();
 for(const [index,id,title]of[[11,'topic-09','One Step Forward'],[12,'topic-10','Some Steps Back']]){
  for(let k=0;k<4;k++){
   await p.evaluate(([i,k])=>deck.slide(i,0,k-1),[index,k]);await p.waitForTimeout(25);
   const r=await p.locator('#'+id).evaluate(s=>{
    const visible=e=>!e.closest('.fragment:not(.visible)'),es=[...s.querySelectorAll('svg text')].filter(visible),r=s.getBoundingClientRect(),scale=r.width/1280,bad=[];
    for(const e of es){const b=e.getBoundingClientRect();if(b.left<r.left-1||b.right>r.right+1||b.top<r.top-1||b.bottom>r.bottom+1)bad.push(['outside',e.textContent]);}
    for(let a=0;a<es.length;a++)for(let b=a+1;b<es.length;b++){const x=es[a].getBoundingClientRect(),y=es[b].getBoundingClientRect();if(Math.min(x.right,y.right)-Math.max(x.left,y.left)>3*scale&&Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top)>3*scale)bad.push(['overlap',es[a].textContent,es[b].textContent]);}
    return {title:s.querySelector('h1').textContent,units:[...s.querySelectorAll('.diagram-unit')].filter(visible).length,bad,scenes:s.querySelectorAll('.limit-scene').length,flows:[...s.querySelectorAll('[data-flow]')].map(e=>e.dataset.flow)};
   });
   if(r.title!==title||r.bad.length||(index===11&&(r.units!==[3,4,7,7][k]||r.flows.some(x=>/shipping|relay/.test(x))))||(index===12&&r.scenes!==4))throw Error(JSON.stringify({width,index,k,...r}));
   states.push({width,index,k,...r});
   await p.locator('#'+id).screenshot({path:path.join(out,width+'-page-'+(index+1)+'-step-'+k+'.png')});
  }
 }
}
await p.emulateMedia({reducedMotion:'no-preference'});await p.goto(url);await ready();
for(let k=0;k<4;k++){
await p.evaluate(k=>deck.slide(11,0,k-1),k);await p.waitForTimeout(750);
const r=await p.locator('#topic-09').evaluate(s=>({held:s.querySelectorAll('.hold-active').length,packets:s.querySelectorAll('.motion-packet').length,running:s.getAnimations({subtree:true}).filter(a=>a.playState==='running').length}));
if(r.held!==[3,1,3,4][k]||r.packets!==[0,3,3,6][k]||!r.running)throw Error(JSON.stringify({k,...r}));motion.push({k,...r});
}
await p.emulateMedia({reducedMotion:'reduce'});await p.waitForTimeout(70);
for(const [index,folder]of[[11,'09-architectural-trade-offs'],[12,'10-technical-limitations']]){
 await p.evaluate(i=>deck.slide(i,0,2),index);await p.waitForTimeout(25);
 await p.locator('section.deck-slide.present .topic-visual').screenshot({path:path.join(root,'slides',folder,'assets','diagram-on-slide.png')});
}
await p.goto(url+'?print-pdf');await ready();await p.waitForFunction(()=>document.querySelectorAll('.pdf-page').length===28);
await p.pdf({path:path.join(root,'serverless-computing.pdf'),printBackground:true,preferCSSPageSize:true});
await b.close();fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify({states,motion},null,2));console.log(JSON.stringify({states:states.length,motion,pages:28}));
})().catch(e=>{console.error(e);process.exit(1)});
})();
