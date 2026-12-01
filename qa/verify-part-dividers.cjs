(function verifyPartDividers(){
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const sharp=require('C:/Users/quyen/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp');
const root=process.argv[2],out=path.join(root,'qa','part-dividers');
fs.mkdirSync(out,{recursive:true});
const order=JSON.parse(fs.readFileSync(path.join(root,'slides','manifest.json'),'utf8'));
const targets=[
 {folder:'01-part-01-overview',id:'part-01',next:'topic-01',page:2},
 {folder:'08-part-02-overview',id:'part-02',next:'topic-08',page:10},
 {folder:'20-part-03-overview',id:'part-03',next:'topic-20',page:23}
];
const failures=[],results=[];
const assert=(ok,detail)=>{if(!ok)failures.push(detail)};
(async()=>{
const browser=await chromium.launch({channel:'msedge',headless:true});
const page=await browser.newPage({viewport:{width:1280,height:768},reducedMotion:'reduce'});
await page.goto(pathToFileURL(path.join(root,'index.html')).href);
await page.waitForFunction(()=>window.deck?.isReady());
await page.evaluate(()=>document.fonts.ready);
for(const t of targets){
 const index=order.indexOf(t.folder);
 assert(index+1===t.page,{kind:'part-position',...t,index});
 await page.evaluate(i=>deck.slide(i,0,-1),index);
 await page.waitForTimeout(25);
 const layout=await page.locator('#'+t.id).evaluate(s=>{
  const figure=s.querySelector('figure').getBoundingClientRect(),title=s.querySelector('.part-title-block').getBoundingClientRect(),r=s.getBoundingClientRect();
  const boxes=[...s.querySelectorAll('.diagram-unit')].flatMap(g=>{
   const cell=g.querySelector('rect').getBoundingClientRect();
   return [...g.querySelectorAll('text')].map(e=>({text:e.textContent,t:e.getBoundingClientRect(),cell}));
  });
  const overflow=boxes.filter(({t,c})=>false);
  return {
   bg:getComputedStyle(s).backgroundColor,
   titleRight:title.right,figureLeft:figure.left,figureWidth:figure.width,slideWidth:r.width,
   fragments:s.querySelectorAll('.fragment').length,
   cues:JSON.parse(s.querySelector('.animation-cues').textContent).length,
   paragraphs:s.querySelectorAll('aside.notes p').length,
   pageNumber:s.querySelector('.page-number').textContent.trim(),
   outsideCell:boxes.filter(({t,cell})=>t.left<cell.left+3||t.right>cell.right-3||t.top<cell.top||t.bottom>cell.bottom).map(x=>x.text)
  };
 });
 assert(layout.bg==='rgb(255, 255, 255)'&&layout.figureLeft>layout.titleRight&&layout.figureWidth/layout.slideWidth<0.36&&layout.fragments===0&&layout.cues===1&&layout.paragraphs===2&&!layout.outsideCell.length,{kind:'part-layout',...t,layout});
 assert(layout.pageNumber===String(t.page).padStart(2,'0')+' / 28',{kind:'page-number',...t,layout});
 await page.locator('#'+t.id).screenshot({path:path.join(out,t.id+'.png')});
 await page.keyboard.press('ArrowRight');await page.waitForTimeout(40);
 const forward=await page.evaluate(()=>({id:deck.getCurrentSlide().id,fragment:deck.getIndices().f}));
 assert(forward.id===t.next&&forward.fragment===-1,{kind:'single-press-enters-content',...t,forward});
 await page.keyboard.press('ArrowLeft');await page.waitForTimeout(40);
 const returned=await page.evaluate(()=>deck.getCurrentSlide().id);
 assert(returned===t.id,{kind:'back-to-part',...t,returned});
 await sharp(path.join(root,'slides',t.folder,'assets','part-overview.svg')).png().toFile(path.join(root,'slides',t.folder,'assets','part-overview.png'));
 results.push({...t,layout,forward,returned});
}
await page.emulateMedia({reducedMotion:'no-preference'});
for(const t of targets){
 await page.evaluate(i=>deck.slide(i,0,-1),order.indexOf(t.folder));await page.waitForTimeout(900);
 const motion=await page.locator('#'+t.id).evaluate(s=>({held:s.querySelectorAll('.hold-active').length,dots:s.querySelectorAll('.motion-packet').length,running:s.getAnimations({subtree:true}).filter(a=>a.playState==='running').length}));
 assert(motion.held===3&&motion.dots===2&&motion.running>=3,{kind:'part-motion',...t,motion});
 results.find(r=>r.id===t.id).motion=motion;
}
await browser.close();
const previews=await Promise.all(targets.map(t=>sharp(path.join(out,t.id+'.png')).resize(640,360).png().toBuffer()));
await sharp({create:{width:1280,height:720,channels:4,background:'#e9eef5'}}).composite(previews.map((input,i)=>({input,left:(i%2)*640,top:Math.floor(i/2)*360}))).png().toFile(path.join(out,'contact.png'));
fs.writeFileSync(path.join(out,'checks.json'),JSON.stringify({results,failures},null,2));
console.log(JSON.stringify({slides:order.length,results,failures}));
if(failures.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1)});
})();
