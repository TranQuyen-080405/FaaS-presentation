(function verifyReferences(){
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const sharp=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp');
const root=process.argv[2],out=path.join(root,'qa','reference-diagrams');
const targets=[{page:4,id:'topic-03',folder:'03-execution-flow',image:'Screenshot 2026-11-30 154733.png'},{page:5,id:'topic-04',folder:'04-request-serving-architectures',image:'Screenshot 2026-11-30 155243.png'},{page:7,id:'topic-06',folder:'06-concurrency-model',image:'Screenshot 2026-11-30 154740.png'},{page:9,id:'topic-08',folder:'08-service-model-comparison',image:'Screenshot 2026-11-30 160009.png'},{page:16,id:'topic-15',folder:'15-billable-resource-inflation',image:'Screenshot 2026-11-30 160110.png'}];
fs.mkdirSync(out,{recursive:true});
const order=JSON.parse(fs.readFileSync(path.join(root,'slides','manifest.json'),'utf8'));
for(const t of targets)t.page=order.indexOf(t.folder)+1;
const failures=[],checks=[];
const check=(ok,row)=>{checks.push({...row,pass:ok});if(!ok)failures.push(row)};
(async()=>{
const browser=await chromium.launch({channel:'msedge',headless:true});
const page=await browser.newPage({viewport:{width:1280,height:768},reducedMotion:'reduce'});
await page.goto(pathToFileURL(path.join(root,'index.html')).href);
await page.waitForFunction(()=>window.deck?.isReady());
await page.evaluate(()=>document.fonts.ready);
for(const t of targets){
 await page.evaluate(n=>deck.slide(n-1,0,2),t.page);
 await page.waitForTimeout(30);
 const row=await page.locator('#'+t.id).evaluate(s=>{
  const outside=[];
  for(const g of s.querySelectorAll('.diagram-unit')){
   const cell=g.querySelector(':scope > rect');if(!cell)continue;
   const c=cell.getBoundingClientRect();
   for(const text of g.querySelectorAll(':scope > text')){
    if(!text.textContent.trim())continue;
    const b=text.getBoundingClientRect();
    if(b.left<c.left+2||b.right>c.right-2||b.top<c.top-1||b.bottom>c.bottom+1)outside.push({label:text.textContent,cell:c,text:b});
   }
  }
  return {white:getComputedStyle(s).backgroundColor==='rgb(255, 255, 255)',fragments:s.querySelectorAll('.fragment').length,outside};
 });
 check(row.white&&row.fragments===3&&!row.outside.length,{kind:'white-layout-and-text-containment',page:t.page,...row});
 await sharp(path.join(root,'slides',t.folder,'assets','diagram-on-slide.svg')).png().toFile(path.join(root,'slides',t.folder,'assets','diagram-on-slide.png'));
}
await page.evaluate(()=>deck.slide([...document.querySelectorAll('section.deck-slide')].findIndex(s=>s.id==='topic-04'),0,2));
const polling=await page.locator('#topic-04').evaluate(s=>{
 const e=s.querySelector('[data-flow="poll-event"]'),p=s.querySelector('[data-flow="poll-result"]');
 const start=e.getPointAtLength(0),end=e.getPointAtLength(e.getTotalLength()),ps=p.getPointAtLength(0),pe=p.getPointAtLength(p.getTotalLength());
 return {eventDown:start.y<end.y,pollUp:ps.y>pe.y,eventArrow:getComputedStyle(e).markerEnd,pollArrow:getComputedStyle(p).markerEnd,models:s.querySelectorAll('.diagram-model').length};
});
check(polling.eventDown&&polling.pollUp&&polling.models===3&&!polling.eventArrow.endsWith('none'),{kind:'serving-models-and-directions',...polling});

await page.evaluate(()=>deck.slide([...document.querySelectorAll('section.deck-slide')].findIndex(s=>s.id==='topic-15'),0,2));
const bars=await page.locator('#topic-15').evaluate(s=>[...s.querySelectorAll('.resource-row')].map(g=>{
 const r=g.querySelector('[data-bar-value]');
 return {resource:g.dataset.resource,provider:g.dataset.provider,value:Number(g.dataset.value),width:Number(r.getAttribute('width')),label:g.querySelector('.bar-value').textContent};
}));
const expected=[['cpu','Actual usage',1],['cpu','Cloudflare',1.01],['cpu','AWS Lambda',2.49],['cpu','GCP',3.63],['memory','Actual usage',1],['memory','Azure',1.57],['memory','AWS Lambda',2.72],['memory','GCP',4.35]];
check(bars.length===8&&expected.every(([metric,provider,value])=>{
 const row=bars.find(r=>r.resource===metric&&r.provider===provider);
 return row?.value===value&&Math.abs(row.width-850*value/4.35)<0.002&&row.label===value.toFixed(2).replace('.',',')+'×';
}),{kind:'source-values-and-common-bar-scale',bars});
const geometry=()=>page.locator('#topic-15').evaluate(s=>[...s.querySelectorAll('[data-bar-value]')].map(e=>['x','y','width','height'].map(k=>e.getAttribute(k))));
const before=await geometry();
await page.emulateMedia({reducedMotion:'no-preference'});
await page.waitForTimeout(450);
const held=await page.locator('#topic-15 .hold-active').count();
const during=await geometry();
check(held===2&&JSON.stringify(before)===JSON.stringify(during),{kind:'sustained-focus-with-fixed-data-geometry',held});
await browser.close();

const source=fs.readFileSync(path.join(root,'..','docs','presentation-content','_work','A-full.txt'),'utf8');
check(['558.74','1.01×','3.63×','1.57×','4.35×','2.49×','2.72×','65%','76%'].every(x=>source.includes(x)),{kind:'values-present-in-paper-text'});
fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify({targets,checks,failures},null,2));
const previews=await Promise.all(targets.map(t=>sharp(path.join(root,'qa','animation-v2','1280x720',`slide-${String(t.page).padStart(2,'0')}-step-03.png`)).resize(640,360).png().toBuffer()));
await sharp({create:{width:1280,height:1080,channels:4,background:'#e9eef5'}}).composite(previews.map((input,i)=>({input,left:(i%2)*640,top:Math.floor(i/2)*360}))).png().toFile(path.join(out,'matched-slides.png'));
console.log(JSON.stringify({checks:checks.length,failures,targets:targets.map(t=>({page:t.page,image:t.image}))}));
if(failures.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1)});
})();
