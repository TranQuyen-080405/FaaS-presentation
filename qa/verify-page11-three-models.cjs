(function verifyThreeModels(){
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{
const root=process.argv[2],out=path.join(root,'qa','page11-three-models');fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({channel:'msedge',headless:true}),p=await b.newPage({viewport:{width:1280,height:768},reducedMotion:'reduce'});
const url=pathToFileURL(path.join(root,'index.html')).href,results=[],motion=[];
async function ready(){await p.waitForFunction(()=>window.deck?.isReady());await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));await Promise.all([...document.querySelectorAll('svg image')].map(e=>new Promise(r=>{const i=new Image();i.onload=r;i.onerror=r;i.src=e.href.baseVal})));});}
for(const [width,height]of[[1280,720],[1920,1080]]){
await p.setViewportSize({width,height:height+48});await p.goto(url);await ready();
for(let k=0;k<4;k++){
await p.evaluate(k=>deck.slide(10,0,k-1),k);await p.waitForTimeout(25);
const r=await p.locator('#topic-08').evaluate(s=>{
 const visible=e=>!e.closest('.fragment:not(.visible)'),es=[...s.querySelectorAll('svg text')].filter(visible),bounds=s.getBoundingClientRect(),scale=bounds.width/1280,bad=[];
 for(const e of es){const r=e.getBoundingClientRect();if(r.left<bounds.left-1||r.right>bounds.right+1||r.top<bounds.top-1||r.bottom>bounds.bottom+1)bad.push(['outside',e.textContent]);}
 for(let a=0;a<es.length;a++)for(let b=a+1;b<es.length;b++){const x=es[a].getBoundingClientRect(),y=es[b].getBoundingClientRect();if(Math.min(x.right,y.right)-Math.max(x.left,y.left)>3*scale&&Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top)>3*scale)bad.push(['overlap',es[a].textContent,es[b].textContent]);}
 for(const g of s.querySelectorAll('.diagram-unit')){if(!visible(g))continue;const cell=g.querySelector('rect').getBoundingClientRect(),text=g.querySelector('text').getBoundingClientRect();if(text.left<cell.left+3||text.right>cell.right-3||text.top<cell.top||text.bottom>cell.bottom)bad.push(['outside-node',g.textContent]);}
 return {bad,models:[...s.querySelectorAll('.service-model')].filter(visible).length,units:[...s.querySelectorAll('.diagram-unit')].filter(visible).length,allModels:[...s.querySelectorAll('[data-model]')].map(e=>e.dataset.model),developer:s.querySelectorAll('.layer-node.developer').length,provider:s.querySelectorAll('.layer-node.provider').length};
});
if(r.bad.length||r.models!==Math.min(k+1,3)||r.units!==[3,6,11,11][k]||r.developer!==6||r.provider!==5)throw Error(JSON.stringify({width,k,...r}));
results.push({width,k,...r});await p.locator('#topic-08').screenshot({path:path.join(out,width+'-step-'+k+'.png')});
}}
await p.emulateMedia({reducedMotion:'no-preference'});await p.goto(url);await ready();
for(let k=0;k<4;k++){await p.evaluate(k=>deck.slide(10,0,k-1),k);await p.waitForTimeout(700);const r=await p.locator('#topic-08').evaluate(s=>({held:s.querySelectorAll('.hold-active').length,packets:s.querySelectorAll('.motion-packet').length,running:s.getAnimations({subtree:true}).filter(a=>a.playState==='running').length}));if(r.held!==[3,3,5,11][k]||r.packets!==[1,1,3,0][k]||!r.running)throw Error(JSON.stringify({k,...r}));motion.push({k,...r});}
await p.emulateMedia({reducedMotion:'reduce'});await p.waitForTimeout(60);
await p.locator('#topic-08 .topic-visual').screenshot({path:path.join(root,'slides','08-service-model-comparison','assets','diagram-on-slide.png')});
await p.goto(url+'?print-pdf');await ready();await p.waitForFunction(()=>document.querySelectorAll('.pdf-page').length===28);
await p.pdf({path:path.join(root,'serverless-computing.pdf'),printBackground:true,preferCSSPageSize:true});
await b.close();fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify({results,motion},null,2));console.log(JSON.stringify({states:results.length,motion,models:['IaaS','PaaS','FaaS']}));
})().catch(e=>{console.error(e);process.exit(1)});
})();
