/* Original Part 3 keyed scenes, adapted to the existing slide template. No runtime fetch. */
(() => {
 'use strict';
 const deck=window.deck,printMode=new URLSearchParams(location.search).has('print-pdf'),reduced=matchMedia('(prefers-reduced-motion: reduce)');
 const sections=[...document.querySelectorAll('section.part3-exact')];
 const models=new Map(sections.map(s=>[s,{rows:JSON.parse(s.querySelector('.p3-scenes').textContent),stage:s.querySelector('.p3-stage'),elements:new Map([...s.querySelectorAll('.p3-stage>.p3-el')].map(e=>[e.dataset.key,e])),index:0,initialized:true,fit:new Map()}]));
 let manualOff=false,started=false;
 const measureRoot=document.createElement('div');measureRoot.className='part3-exact';measureRoot.style.cssText='position:fixed;left:-10000px;top:0;visibility:hidden;pointer-events:none;width:1440px;height:570px';const measureStage=document.createElement('div');measureStage.className='p3-stage';measureStage.style.transform='none';measureRoot.append(measureStage);document.body.append(measureRoot);
 const controls=document.querySelector('.view-controls'),compare=document.createElement('button'),replay=document.createElement('button');
 compare.type=replay.type='button';compare.id='part3-compare';replay.id='part3-replay';compare.hidden=replay.hidden=true;compare.title='Switch original comparison (C)';replay.title='Replay original animation (R)';compare.textContent='Compare';replay.textContent='Replay';controls.prepend(replay);controls.prepend(compare);
 const motion=()=>!printMode&&!reduced.matches&&!document.hidden&&!manualOff;
 const visibleItems=s=>s.els.filter(e=>!e.id.startsWith('cite-')&&e.id!=='evidence');
 const htmlFor=o=>(o.html&&!/^(paper|node|net|shape)/.test(o.cls))?'<div>'+o.html+'</div>':o.html;
 function geometry(el,o){Object.assign(el.style,{left:o.x+'px',top:((o.y-40)*.78)+'px',width:o.w+'px',height:(o.h*.78)+'px',fontSize:o.size?o.size+'px':'',borderRadius:o.radius?o.radius+'px':'',textAlign:o.align||''});}
 function fitText(m,o,idx){
  if(!o.html||/^(paper|net|shape|edge|arrow-svg)/.test(o.cls)||!o.size)return o.size||0;
  const key=idx+':'+o.id;if(m.fit.has(key))return m.fit.get(key);
  const test=document.createElement('div');test.className='p3-el '+o.cls+' p3-measure';test.innerHTML=htmlFor(o);geometry(test,o);test.style.transition='none';test.style.animation='none';test.style.left='0px';test.style.top='0px';measureStage.append(test);let size=o.size;
  for(let i=0;i<14;i++){if(test.scrollHeight<=test.clientHeight+2&&test.scrollWidth<=test.clientWidth+2)break;size*=.94;test.style.fontSize=size+'px';}
  test.remove();m.fit.set(key,size);return size;
 }
 function draw(section,index,force=false){
  const m=models.get(section),row=m.rows[index],scene=row.scene,dir=index>=m.index?1:-1,on=motion()&&!force,items=visibleItems(scene),ids=new Set(items.map(o=>o.id));
  section.classList.toggle('p3-motion-off',!motion());
  for(const [key,el] of m.elements){if(!ids.has(key)){clearTimeout(el._remove);el.style.setProperty('--shift',(-dir*25)+'px');if(key==='right'&&m.rows[m.index].sourceIndex===0&&row.sourceIndex===1){el.style.left='720px';el.style.width='639px';}el.classList.add('out');el._remove=setTimeout(()=>{if(el.classList.contains('out')){el.remove();m.elements.delete(key);}},on?700:0);}}
  for(const o of items){let el=m.elements.get(o.id),fresh=!el;if(fresh){el=document.createElement('div');el.dataset.key=o.id;m.elements.set(o.id,el);m.stage.append(el);}clearTimeout(el._remove);const oldHtml=el._html??el.innerHTML,body=htmlFor(o),changed=oldHtml!==body;el.className='p3-el '+o.cls+((o.cls==='muted'&&o.y>=580)?' p3-takeaway':'');if(fresh&&m.initialized&&on)el.classList.add('fresh');el.style.setProperty('--shift',(dir*22)+'px');geometry(el,o);el.style.transitionDelay=fresh&&on?(o.delay||0)+'ms':'0ms';
   if(changed){el.innerHTML=body;if(!fresh&&m.initialized&&on&&o.id!=='network')el.animate([{opacity:.35},{opacity:1}],{duration:440,easing:'ease-out'});}el._html=body;
   if(o.size)el.style.fontSize=fitText(m,o,index)+'px';
   if(fresh&&m.initialized&&on){el.getBoundingClientRect();requestAnimationFrame(()=>el.classList.remove('fresh'));}else el.classList.remove('fresh');
  }
  const evidence=scene.els.find(e=>e.id==='evidence');let caption='';if(evidence){const tmp=document.createElement('div');tmp.innerHTML=evidence.html.split(/<a\b/)[0];caption=tmp.textContent.replace(/^[ ·]+|[ ·]+$/g,'');}
  section.querySelector('.p3-source-caption').textContent=caption;
  section.querySelector('.p3-topic').textContent='PART 03. '+(scene.topic||'From Vision to Reality');section.dataset.sourceState=row.sourceIndex;section.dataset.sourceTitle=scene.title;m.index=index;m.initialized=true;
 }
 function syncMotion(){for(const [s,m] of models){const on=motion()&&s.classList.contains('present');s.classList.toggle('p3-motion-off',!on);for(const svg of m.stage.querySelectorAll('svg')){if(typeof svg.pauseAnimations==='function'){if(on)svg.unpauseAnimations();else svg.pauseAnimations();}}}}
 function setMotionEnabled(enabled){const nextOff=!Boolean(enabled);if(nextOff===manualOff)return;manualOff=nextOff;syncMotion();document.dispatchEvent(new CustomEvent('part3-motion-change'));}
 function update(force=false){
  if(printMode)return;
  const s=deck.getCurrentSlide(),m=models.get(s);compare.hidden=replay.hidden=!m;
  if(m){const k=Math.min(Math.max(0,(deck.getIndices().f??-1)+1),m.rows.length-1);if(k!==m.index||force)draw(s,k,force);const row=m.rows[k],group=row.scene.compare,peers=m.rows.filter(r=>group&&r.scene.compare===group);compare.hidden=peers.length<2;compare.textContent='Compare '+(peers.findIndex(r=>r===row)+1)+'/'+peers.length;document.getElementById('notes-meta').textContent=String(deck.getIndices().h+1).padStart(2,'0')+' / '+deck.getTotalSlides()+' · English Notes · '+row.scene.title;const noteBox=document.getElementById('notes-content');noteBox.lang='en';document.getElementById('notes-panel').lang='en';noteBox.replaceChildren(...row.note.trim().split(/\n\s*\n/).map((text,i)=>{const p=document.createElement('p');p.textContent=text;p.className='is-reading';p.dataset.scriptParagraph=row.paragraphs[i];p.setAttribute('aria-current','true');return p;}));noteBox.scrollTop=0;if(!document.getElementById('notes-panel').hidden){document.querySelector('#notes-content .is-reading')?.scrollIntoView({block:'nearest',behavior:'instant'});}}
  syncMotion();
 }
 function switchCompare(){const s=deck.getCurrentSlide(),m=models.get(s);if(!m)return;const row=m.rows[m.index],key=row.scene.compare;if(!key)return;const peers=m.rows.map((r,i)=>r.scene.compare===key?i:-1).filter(i=>i>=0);if(peers.length<2)return;const next=peers[(peers.indexOf(m.index)+1)%peers.length];deck.slide(deck.getIndices().h,0,next-1);}
 function restart(){const s=deck.getCurrentSlide(),m=models.get(s);if(!m)return;document.dispatchEvent(new CustomEvent('part3-replay'));if(!motion())return;for(const el of m.elements.values()){if(el.classList.contains('out'))continue;el.getAnimations().forEach(a=>a.cancel());el.animate([{opacity:0,transform:'translateY(12px)'},{opacity:1,transform:'translateY(0)'}],{duration:550,delay:el.classList.contains('shape')?0:100,easing:'cubic-bezier(.22,.75,.22,1)',fill:'backwards'});for(const child of el.querySelectorAll('.trace,.busy-track i,.edge circle,.packet')){child.style.animation='none';child.getBoundingClientRect();child.style.animation='';}if(el.matches('.barfill,.timebar')){el.style.animation='none';el.getBoundingClientRect();el.style.animation='';}}}
 function init(){if(started)return;started=true;for(const [s,m] of models)draw(s,printMode?m.rows.length-1:0,true);update();syncMotion();document.documentElement.dataset.part3Ready='true';}
 compare.addEventListener('click',switchCompare);replay.addEventListener('click',restart);
 document.addEventListener('keydown',e=>{if(e.defaultPrevented||e.ctrlKey||e.metaKey||e.altKey||e.target.closest('input,textarea,select,[contenteditable="true"]')||!models.has(deck.getCurrentSlide()))return;const k=e.key.toLowerCase();if(k==='c'){e.preventDefault();switchCompare();}else if(k==='r'){e.preventDefault();restart();}else if(k==='a'){e.preventDefault();const enabled=!manualOff;setMotionEnabled(!enabled);}});
 for(const event of ['slidechanged','fragmentshown','fragmenthidden'])deck.on(event,()=>update());deck.on('ready',init);if(deck.isReady())init();document.addEventListener('visibilitychange',syncMotion);reduced.addEventListener('change',()=>update(true));document.fonts.ready.then(()=>{for(const m of models.values())m.fit.clear();if(started&&!printMode)update(true);});
 window.part3Source={models,draw,update,restart,syncMotion,compare:switchCompare,setMotionEnabled,getMotionEnabled:()=>!manualOff};
})();
