from pathlib import Path
import json,re,html,hashlib,zipfile
R=Path('.');D=json.loads((R/'qa/part3-import/source-scenes.json').read_text(encoding='utf-8'));groups=json.loads((R/'qa/part3-import/logical-slide-map.json').read_text(encoding='utf-8'));order=json.loads((R/'slides/manifest.json').read_text())
source=R/'Serverless_Presentation_part3.html';assert hashlib.sha256(source.read_bytes()).hexdigest()==D['sourceHash']
editorial_path=R/'qa/part3-exact/editorial.json'
editorial=json.loads(editorial_path.read_text(encoding='utf-8')) if editorial_path.exists() else {}
active_states=[i for g in groups for i in g['source_scene_indices']]
assert len(active_states)==len(set(active_states)) and all(0<=i<64 for i in active_states)
backup=R/'qa/backups/before-exact-part3.zip'
if not backup.exists():
 with zipfile.ZipFile(backup,'w',zipfile.ZIP_DEFLATED) as z:
  for f in ['index.html','script.md','serverless-computing.pdf','build.py','presentation.js','shared/layout.html','shared/script-intro.md','slides/content-map.json','slides/part3-theme.css','README.md','storyboard.md','diagram-sources.md','qa/part3-import/logical-slide-map.json']:
   z.write(R/f,f)
  for g in groups:
   for p in (R/'slides'/g['folder']).rglob('*'):
    if p.is_file():z.write(p,p.as_posix())
keep=[f for f in order if f not in {g['folder'] for g in groups}]
hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for f in keep for p in (R/'slides'/f).rglob('*') if p.is_file()}
(R/'qa/part3-exact/preserved-slides.json').write_text(json.dumps(hashes,indent=2),encoding='utf-8')
ESC=lambda s:html.escape(str(s),quote=True)
def view_elements(scene):return [e for e in scene['els'] if not (e['id'].startswith('cite-') or e['id']=='evidence')]
def caption(scene):
 e=next((x for x in scene['els'] if x['id']=='evidence'),None)
 return html.unescape(re.sub('<[^>]+>','',re.split(r'<a\b',e['html'])[0]).strip(' ·')) if e else ''
def element(e):
 style=f'left:{e["x"]}px;top:{(e["y"]-40)*.78}px;width:{e["w"]}px;height:{e["h"]*.78}px;'
 if e.get('size'):style+=f'font-size:{e["size"]}px;'
 if e.get('align'):style+='text-align:'+e['align']+';'
 if e.get('radius'):style+='border-radius:'+str(e['radius'])+'px;'
 body=e['html'];body=('<div>'+body+'</div>') if body and not re.match(r'^(paper|node|net|shape)',e['cls']) else body
 return '<div class="p3-el '+e['cls']+'" data-key="'+ESC(e['id'])+'" style="'+ESC(style)+'">'+body+'</div>'
for g in groups:
 d=R/'slides'/g['folder'];old=(d/'slide.html').read_text(encoding='utf-8');sid=re.search(r'<section[^>]* id="([^"]+)"',old)[1];duration=re.search(r'data-duration="(\d+)"',old)[1]
 refs=re.search(r'<footer[\s\S]*?</footer>',old)[0]
 scenes=[json.loads(json.dumps(D['slides'][i])) for i in g['source_scene_indices']];notes=[editorial.get('note_overrides',{}).get(str(i),D['notes'][i]) for i in g['source_scene_indices']]
 for original_index,scene in zip(g['source_scene_indices'],scenes):
  override=editorial.get('scene_overrides',{}).get(str(original_index),{})
  if 'title' in override:scene['title']=override['title']
  for element_ in scene['els']:
   if element_['id'] in override.get('element_html',{}):element_['html']=override['element_html'][element_['id']]
 plans=[];paragraphs=[];scene_rows=[]
 for i,(scene,note) in enumerate(zip(scenes,notes)):
  pp=re.split(r'\n\s*\n',note.strip());indices=list(range(len(paragraphs)+1,len(paragraphs)+len(pp)+1));paragraphs+=pp
  plans.append({'cue':scene['title'],'paragraphs':indices,'focus':'','idle':[],'flows':[]})
  scene_rows.append({'sourceIndex':g['source_scene_indices'][i],'scene':scene,'note':note,'paragraphs':indices})
 payload=json.dumps(scene_rows,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
 markers=''.join('<span class="fragment p3-step" data-fragment-index="'+str(i)+'" aria-hidden="true"></span>' for i in range(len(scenes)-1))
 subtitle='PART 03. '+scenes[0].get('topic','From Vision to Reality')
 markup='<section class="deck-slide topic-slide part3-exact" id="'+sid+'" data-part="3" data-notes-lang="en" data-duration="'+duration+'" data-source-state="'+str(g['source_scene_indices'][0])+'" aria-labelledby="title-'+sid+'"><div class="slide-inner"><header><h1 id="title-'+sid+'">'+ESC(g['title'])+'</h1><p class="lede p3-topic">'+ESC(subtitle)+'</p></header><div class="p3-viewport" role="group" aria-label="Animated original Part 3 content"><div class="p3-stage">'+''.join(element(e) for e in view_elements(scenes[0]))+'</div><div class="p3-source-caption">'+ESC(caption(scenes[0]))+'</div>'+markers+'</div>'+refs+'</div><script type="application/json" class="p3-scenes">'+payload+'</script>{{speaker_notes}}</section>\n'
 prior=(d/'script.md').read_text(encoding='utf-8');meaning=re.search(r'### Ý nghĩa và mạch lập luận\s*\n([\s\S]*?)(?=\n### )',prior)[1].strip()
 meaning=editorial.get('meaning_overrides',{}).get(g['folder'],meaning)
 controls='\n\n'.join(('Khi vào slide' if j==0 else 'Bấm '+str(j))+' — trạng thái nguồn '+str(row['sourceIndex']+1)+': '+row['scene']['title']+'. English Notes: đoạn '+', '.join(map(str,row['paragraphs']))+'.' for j,row in enumerate(scene_rows))
 script='# '+g['title']+'\n\n### Ý nghĩa và mạch lập luận\n\n'+meaning+'\n\n### Nội dung trên slide\n\n'+'\n'.join('- '+s['title'] for s in scenes)+'\n\n### Speaker Script\n\n'+'\n\n'.join(paragraphs)+'\n\n### Điều khiển diagram và figure\n\n'+controls+'\n\n### Nguồn và phạm vi\n\nEnglish Notes theo các trạng thái được giữ lại từ Serverless_Presentation_part3.html. Các phần giới thiệu paper và kết quả thực nghiệm đã được lược bỏ theo yêu cầu; lời nói được chỉnh tương ứng ở những đoạn chuyển ý có nhắc tên paper. Giữ chuyển động theo khóa đối tượng, các phần xuất hiện hoặc rời khỏi hình, vị trí của function và model, luồng dữ liệu, timeline và biểu đồ. Chỉ điều chỉnh template, kiểu chữ, màu, khung và tỷ lệ bố trí để khớp bộ hiện tại.\n\n'+g['sources']+'\n'
 for name,body in [('slide.html',markup),('styles.css','/* Original scene geometry and motion; shared theme: slides/part3-exact.css. */\n'+('#'+sid+' .p3-source-caption{display:none}\n' if g.get('hide_source_caption') else '')),('script.md',script),('content.md',script),('animation.json',json.dumps(plans,ensure_ascii=False,indent=2)+'\n')]: (d/name).write_text(body,encoding='utf-8')
 (d/'assets/original-scenes.json').write_text(json.dumps(scene_rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 g['reveal_stages']=len(scenes);g['notes_language']='en';g['notes_fidelity']='edited to omit paper discussion' if any(str(i) in editorial.get('note_overrides',{}) for i in g['source_scene_indices']) else 'verbatim';g['animation_fidelity']='original keyed scenes and timing';g['assets']=['original-scenes.json'];g['role']='content'
# Carry only source CSS for scene objects and its keyframes, scoped to Part 3.
raw=re.search(r'<style>([\s\S]*?)</style>',source.read_text(encoding='utf-8'))[1];raw=re.sub(r'/\*[\s\S]*?\*/','',raw)
allowed=set('el shape white dark blueText muted paper source arrow node net miniPill outline tile soft fn job bib edge paper-kicker bartrack barbase barfill timebar fusiongroup busy-track wave worker flowlabel ghost marker dot smallcaps stage-line paper-graphic pulsebox gpu-chip warning-chip arrow-svg'.split())
css=[];pos=0
while pos<len(raw):
 start=raw.find('{',pos)
 if start<0:break
 selector=raw[pos:start].strip();end=start+1;depth=1
 while end<len(raw) and depth:
  if raw[end]=='{':depth+=1
  elif raw[end]=='}':depth-=1
  end+=1
 body=raw[start+1:end-1];pos=end
 if selector.startswith('@keyframes'):
  css.append(selector+'{'+body+'}');continue
 if selector.startswith('@'):continue
 picked=[s.strip() for s in selector.split(',') if (re.match(r'\.([\w-]+)',s.strip()) and re.match(r'\.([\w-]+)',s.strip())[1] in allowed)]
 if picked:css.append(','.join('.part3-exact .p3-stage '+s.replace('.el','.p3-el') for s in picked)+'{'+body+'}')
css='\n'.join(css)
for name in ['send','back','ping','edgePacket','growBar','working','drawTrace','pulseBox']:css=re.sub(r'(?<![\w.-])'+name+r'(?![\w-])','p3-original-'+name,css)
(R/'slides/part3-exact.css').write_text(css+'\n',encoding='utf-8')
with (R/'slides/part3-exact.css').open('a',encoding='utf-8') as f:f.write('''
/* Existing deck template: white paper, Segoe UI, blue compute and teal services. */
.part3-exact .p3-stage [data-key="p6"],.part3-exact .p3-stage [data-key="p7"]{visibility:hidden}
.part3-exact,.part3-exact .slide-inner{background:#fff}.part3-exact .p3-viewport{grid-column:1/-1;position:relative;width:1152px;height:456px;overflow:visible}.part3-exact .p3-stage{position:absolute;inset:0 auto auto 0;width:1440px;height:570px;overflow:hidden;transform:scale(.8);transform-origin:0 0;--paper:#fff;--blue:#1d4ed8;--ink:#111827;--muted:#64748b;--dur:610ms;--ease:cubic-bezier(.25,.8,.25,1);font:30px var(--font);isolation:isolate}.part3-exact .p3-stage .p3-el{font-family:var(--font);letter-spacing:-.02em}.part3-exact .p3-stage .shape{background:#eff6ff;border:1.6px solid #2563eb;border-radius:12px}.part3-exact .p3-stage .white{color:#111827}.part3-exact .p3-stage .tile,.part3-exact .p3-stage .fn,.part3-exact .p3-stage .job{background:#eff6ff;color:#1d4ed8;border:1.6px solid #2563eb;border-radius:12px}.part3-exact .p3-stage .job{border-radius:6px}.part3-exact .p3-stage .soft{background:#edf6f3;color:#111827;border:1.6px solid #0f766e;border-radius:12px}.part3-exact .p3-stage .node{border-radius:12px}.part3-exact .p3-stage .paper{background:#fff;border:1px solid #cbd5e1;border-radius:8px}.part3-exact .p3-stage .fusiongroup{border-color:#0f766e;background:#f0f8f6;border-radius:12px;color:#0f766e}.part3-exact .p3-stage .busy-track i{background:#c62828}.part3-exact .p3-stage [data-key^="warm"]{border-color:#c62828;background:#fff5f5}.part3-exact .p3-stage [data-key="newcontainer"]{border-color:#2563eb;background:#eff6ff}.part3-exact .p3-stage .tile strong,.part3-exact .p3-stage .soft strong{color:inherit}.part3-exact .p3-stage .worker small{margin-top:7px}.part3-exact .p3-source-caption{position:absolute;top:100%;margin-top:5px;left:0;right:0;color:#64748b;font:13px/15px var(--font);pointer-events:none}.part3-exact .p3-step{position:absolute;width:1px;height:1px;overflow:hidden;opacity:0!important;pointer-events:none}.part3-exact .p3-stage .p3-measure{position:absolute;visibility:hidden;pointer-events:none}.part3-exact .p3-stage .p3-measure,.part3-exact .p3-stage .p3-measure *{animation:none!important;transition:none!important}.part3-exact:not(.present) .p3-el,.part3-exact:not(.present) .p3-el *,.p3-motion-off .p3-el,.p3-motion-off .p3-el *{animation-play-state:paused!important}.p3-motion-off .p3-el,.p3-motion-off .p3-el *{transition:none!important}.p3-motion-off .p3-stage .p3-el.out{display:none}.p3-motion-off .p3-stage .packet,.p3-motion-off .p3-stage .pulse,.p3-motion-off .p3-stage .edge circle,.p3-motion-off .p3-stage .arrow-svg circle{visibility:hidden}.part3-exact .p3-viewport .p3-stage .barfill,.part3-exact .p3-viewport .p3-stage .timebar{transition:width var(--dur) var(--ease),left var(--dur) var(--ease),top var(--dur) var(--ease)}
.p3-motion-off .p3-stage .p3-el,.p3-motion-off .p3-stage .p3-el *{animation:none!important}.p3-motion-off .p3-stage .barfill,.p3-motion-off .p3-stage .timebar{transform:none!important}
@media(prefers-reduced-motion:reduce){.part3-exact .p3-el,.part3-exact .p3-el *{animation:none!important;transition:none!important}.part3-exact .p3-stage .barfill,.part3-exact .p3-stage .timebar{transform:none!important}}
@media print{.part3-exact .p3-el,.part3-exact .p3-el *{animation:none!important;transition:none!important}.part3-exact .p3-el.out{display:none!important}.part3-exact .p3-stage .barfill,.part3-exact .p3-stage .timebar{transform:none!important}}
''')
p=R/'slides/content-map.json';rows=json.loads(p.read_text(encoding='utf-8'));by={g['folder']:g for g in groups};rows=[by.get(x['folder'],x) for x in rows];p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(R/'qa/part3-import/logical-slide-map.json').write_text(json.dumps(groups,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(R/'qa/part3-exact/source-notes.json').write_text(json.dumps(D['notes'],ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=R/'shared/layout.html';s=p.read_text(encoding='utf-8')
if 'slides/part3-exact.css' not in s:s=s.replace('<link rel="stylesheet" href="slides/part3-theme.css">','<link rel="stylesheet" href="slides/part3-theme.css">\n  <link rel="stylesheet" href="slides/part3-exact.css">')
if 'part3-scenes.js' not in s:s=s.replace('<script defer src="presentation.js"></script>','<script defer src="presentation.js"></script>\n  <script defer src="part3-scenes.js"></script>')
s=s.replace('an Thank you for your listening slide','a closing slide').replace('research figures and Vietnamese speaker notes','research figures, Vietnamese notes for Parts 1–2, and original English notes for Part 3')
p.write_text(s,encoding='utf-8')
p=R/'build.py';s=p.read_text(encoding='utf-8');s=s.replace('        values = {\n','        notes_language = parsed.sections[0].get("data-notes-lang", "vi")\n        if notes_language not in ("en", "vi"):\n            raise ValueError(f"{source}: unsupported notes language")\n        values = {\n',1) if 'notes_language =' not in s else s
s=s.replace("'<aside class=\"notes\" lang=\"vi\">\\n'", "'<aside class=\"notes\" lang=\"' + notes_language + '\">\\n'");p.write_text(s,encoding='utf-8')
p=R/'presentation.js';s=p.read_text(encoding='utf-8');needle="      const notes = slide.querySelector('aside.notes');"
if 'panel.lang = notes.lang' not in s:s=s.replace(needle,needle+"\n      panel.lang = notes.lang || 'vi';\n      notesContent.lang = panel.lang;")
p.write_text(s,encoding='utf-8')
p=R/'shared/script-intro.md';s=p.read_text(encoding='utf-8');s=s.replace('Phần Speaker Script là lời nói tiếng Việt và là nguồn của speaker notes.','Phần Speaker Script là nguồn của speaker notes: Part 1–2 giữ lời nói tiếng Việt; Part 3 giữ nguyên văn English Notes từ file nguồn.');s=s.replace('Chữ hiển thị trên slide dùng tiếng Anh; phần Speaker Script và speaker notes giữ tiếng Việt.','Chữ hiển thị trên slide dùng tiếng Anh. Speaker Script và notes của Part 3 giữ nguyên văn tiếng Anh; các phần còn lại giữ tiếng Việt.');s+='\nPart 3 giữ slide mở đầu và các trạng thái nguồn còn lại sau chỉnh sửa nội dung theo yêu cầu. Số trang chỉ tăng khi đổi slide chủ đề. C: so sánh; R: phát lại; A: bật/tắt chuyển động.\n';p.write_text(s,encoding='utf-8')
p=R/'README.md';s=p.read_text(encoding='utf-8');s+='\nPart 3 dùng part3-scenes.js và English Notes của các trạng thái đang được giữ lại. Chỉnh sửa nội dung theo yêu cầu được ghi ở qa/part3-exact/editorial.json. C: so sánh; R: phát lại; A: bật/tắt chuyển động.\n';p.write_text(s,encoding='utf-8')
print(f'Built {len(active_states)} retained source states across {len(groups)} Part 3 content slides.')
