const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{
const root=process.argv[2],out=path.join(root,'qa','page14-latency-bars');fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({channel:'msedge',headless:true}),p=await b.newPage({viewport:{width:1280,height:768},reducedMotion:'reduce'}),states=[],motion=[];
const url=pathToFileURL(path.join(root,'index.html')).href;
async function ready(){await p.waitForFunction(()=>window.deck?.isReady());await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})));await Promise.all([...document.querySelectorAll('svg image')].map(e=>new Promise(r=>{const i=new Image();i.onload=r;i.onerror=r;i.src=e.href.baseVal})));});}
for(const [width,height]of[[1280,720],[1920,1080]]){
await p.setViewportSize({width,height:height+48});await p.goto(url);await ready();
for(let k=0;k<4;k++){
 await p.evaluate(k=>deck.slide(13,0,k-1),k);await p.waitForTimeout(25);
 const r=await p.locator('#topic-12').evaluate(s=>{
 const vis=e=>!e.closest('.fragment:not(.visible)'),es=[...s.querySelectorAll('svg text')].filter(vis),r=s.getBoundingClientRect(),scale=r.width/1280,bad=[];
 for(const e of es){const b=e.getBoundingClientRect();if(b.left<r.left-1||b.right>r.right+1||b.top<r.top-1||b.bottom>r.bottom+1)bad.push(['outside',e.textContent]);}
 for(let a=0;a<es.length;a++)for(let b=a+1;b<es.length;b++){const x=es[a].getBoundingClientRect(),y=es[b].getBoundingClientRect();if(Math.min(x.right,y.right)-Math.max(x.left,y.left)>3*scale&&Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top)>3*scale)bad.push(['overlap',es[a].textContent,es[b].textContent]);}
 const panels=[s.querySelector('.with-storage'),s.querySelector('.without-storage')];
 return {bad,machines:panels.map(g=>g.querySelectorAll('.ec2-machine').length),cards:panels.map(g=>{const r=g.querySelector('.comparison-card').getBBox();return {x:r.x,y:r.y,w:r.width,h:r.height};}),visible:panels.every(vis),values:panels.map(g=>Number(g.dataset.valueMs)),forbidden:/303 ms/.test(s.textContent),dynamodb:[...s.querySelectorAll('.latency-row')].filter(e=>e.dataset.label.startsWith('DynamoDB')).every(e=>Number(e.dataset.ms)===11),bars:[...s.querySelectorAll('.latency-row')].map(e=>({ms:Number(e.dataset.ms),width:Number(e.querySelector('.latency-bar').getAttribute('width')),x:Number(e.querySelector('.latency-bar').getAttribute('x'))})),benchmarkAbove:s.querySelector('.s3-evidence').getBBox().y+s.querySelector('.s3-evidence').getBBox().height<s.querySelector('.comparison-card').getBBox().y};
 });
 if(r.bad.length||r.forbidden||r.bars.length!==5||r.bars.some((b,i)=>b.ms!==[108,106,11,11,.29][i]||b.x!==240||Math.abs(b.width-820*b.ms/108)>1e-5)||!r.dynamodb||!r.benchmarkAbove||!r.visible||r.machines.some(n=>n!==2)||r.values[0]!==106||r.values[1]!==.29||r.cards[0].w!==r.cards[1].w||r.cards[0].y!==r.cards[1].y)throw Error(JSON.stringify({width,k,...r}));
 states.push({width,k,...r});await p.locator('#topic-12').screenshot({path:path.join(out,width+'-step-'+k+'.png')});
}}
await p.emulateMedia({reducedMotion:'no-preference'});await p.goto(url);await ready();
for(let k=0;k<4;k++){
await p.evaluate(k=>deck.slide(13,0,k-1),k);await p.waitForTimeout(750);
const r=await p.locator('#topic-12').evaluate(s=>({held:s.querySelectorAll('.hold-active').length,packets:s.querySelectorAll('.motion-packet').length,running:s.getAnimations({subtree:true}).filter(a=>a.playState==='running').length}));
if(r.held!==[1,1,1,2][k]||r.packets!==[0,2,2,4][k]||!r.running)throw Error(JSON.stringify({k,...r}));motion.push({k,...r});
}
await p.emulateMedia({reducedMotion:'reduce'});await p.waitForTimeout(70);await p.locator('#topic-12 .topic-visual').screenshot({path:path.join(root,'slides','12-distributed-benchmark','assets','communication-comparison.png')});
await p.goto(url+'?print-pdf');await ready();await p.waitForFunction(()=>document.querySelectorAll('.pdf-page').length===22);await p.pdf({path:path.join(root,'serverless-computing.pdf'),printBackground:true,preferCSSPageSize:true});
await b.close();fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify({states,motion},null,2));console.log(JSON.stringify({states:states.length,motion,machinesPerPanel:2,pdfPages:22}));
})().catch(e=>{console.error(e);process.exit(1)});
