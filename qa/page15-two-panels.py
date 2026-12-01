from pathlib import Path
import re,json,zipfile,html
root=Path(r"D:\QUYEN_LAPTOP\my_desk\HCMUT STUDY K261\Cloud Computing\Seminar\serverless-presentation")
d=root/"slides/12-distributed-benchmark";backup=root/"qa/backups/before-page15-side-by-side.zip";assert not backup.exists()
with zipfile.ZipFile(backup,"w",zipfile.ZIP_DEFLATED) as z:
 for f in d.rglob("*"):
  if f.is_file():z.write(f,f.relative_to(root).as_posix())
 for n in ["index.html","script.md","serverless-computing.pdf","storyboard.md"]:z.write(root/n,n)
sid="storage-versus-direct"
s=[f'<svg id="{sid}" xmlns="http://www.w3.org/2000/svg" width="1152" height="456" viewBox="0 0 1152 456" role="img" aria-labelledby="{sid}-title {sid}-desc">',
f'<title id="{sid}-title">Two communication paths: intermediary storage and direct network messaging</title>',
f'<desc id="{sid}-desc">Two side-by-side panels each show two EC2 machines. Left: a writer and reader exchange data through S3; the 106 ms label retains the paper EC2 write+read measurement, not a new two-host end-to-end measurement. Right: two EC2 machines communicate directly with ZeroMQ, 0.29 ms network round trip. Supporting S3 results are Lambda 108 ms and EC2 106 ms. CIDR 2019 Table 1 reports approximately 365 times latency for EC2 S3 I/O relative to ZeroMQ.</desc>','<defs>']
for k,c in [("storage","#b26700"),("direct","#0f766e")]:
 s.append(f'<marker id="{sid}-{k}-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10" fill="none" stroke="{c}" stroke-width="1.5"/></marker>')
s+=['</defs>','<rect width="1152" height="456" fill="#fff" aria-hidden="true"/>']
def add(x):s.append(x)
def text(x,y,label,cls="",anchor="start"):
 add(f'<text x="{x:g}" y="{y:g}" dominant-baseline="central" text-anchor="{anchor}" class="comparison-text {cls}">{html.escape(label)}</text>')
def machine(x,name):
 add(f'<g class="ec2-machine" data-machine="{name}"><rect x="{x}" y="252" width="120" height="72" rx="7" class="machine-case"/>')
 for dx in [14,25,36]:add(f'<circle cx="{x+dx}" cy="263" r="2" fill="#94a3b8"/>')
 text(x+60,289,name,"machine-name","middle")
 add(f'<path d="M{x+18} 313H{x+102}" class="machine-vent"/></g>')
def edge(path,name,kind):
 add(f'<path d="{path}" class="communication-edge {kind}" data-flow="{name}" marker-end="url(#{sid}-{kind}-arrow)"/>')
text(0,14,"1 KB · CIDR 2019","context")
# Both panels stay visible; clicks guide attention rather than rebuilding the layout.
add('<g class="with-storage figure-panel" data-step="1" data-value-ms="106" data-primitive="write+read">')
add('<rect x="1" y="46" width="550" height="330" rx="14" class="comparison-card"/>')
add('<path d="M25 47H145" class="card-accent storage"/>')
text(25,80,"Có storage trung gian","case-title storage")
text(25,112,"EC2 I/O · write + read","method")
text(276,177,"106 ms","latency storage","middle")
machine(25,"EC2 A");machine(407,"EC2 B")
add('<path d="M210 264V307C210 321 342 321 342 307V264" class="storage-body"/><ellipse cx="276" cy="264" rx="66" ry="10" class="storage-body"/>')
text(276,291,"S3","storage-label","middle")
edge("M145 288H210","storage-write","storage")
edge("M342 288H407","storage-read","storage")
add('<g class="storage-operation-labels fragment" data-step="1" data-fragment-index="0">')
text(177,266,"Write","arrow-label storage","middle")
text(375,266,"Read","arrow-label storage","middle")
add('</g>')
text(276,354,"Luồng trao đổi minh họa","diagram-caption","middle")
add('<rect x="2" y="47" width="548" height="328" rx="13" class="reading-frame storage-outline"/></g>')
add('<g class="without-storage figure-panel" data-step="2" data-value-ms="0.29" data-primitive="round-trip">')
add('<rect x="601" y="46" width="550" height="330" rx="14" class="comparison-card"/>')
add('<path d="M625 47H745" class="card-accent direct"/>')
text(625,80,"Không storage trung gian","case-title direct")
text(625,112,"ZeroMQ · network round trip","method")
text(876,177,"0,29 ms","latency direct","middle")
machine(625,"EC2 A");machine(1007,"EC2 B")
edge("M745 273H1007","direct-outbound","direct")
edge("M1007 305H745","direct-return","direct")
add('<g class="direct-operation-label fragment" data-step="2" data-fragment-index="1">')
text(876,289,"ZeroMQ","direct-label direct","middle")
add('</g>')
text(876,354,"Truyền trực tiếp qua mạng","diagram-caption","middle")
add('<rect x="602" y="47" width="548" height="328" rx="13" class="reading-frame direct-outline"/></g>')
add('<g class="s3-evidence figure-panel" data-step="0">')
text(0,406,"Cùng S3: Lambda 108 ms ≈ EC2 106 ms","evidence")
add('<rect x="0" y="389" width="770" height="35" rx="6" class="reading-frame evidence-outline"/></g>')
add('<g class="comparison-takeaway fragment" data-step="3" data-fragment-index="2">')
text(0,442,"Storage trung gian làm tăng độ trễ","takeaway")
text(1020,408,"~365×","ratio storage","middle")
text(1020,442,"EC2/S3 so với ZeroMQ","ratio-caption","middle")
add('</g></svg>')
svg="\n".join(s)
f=d/"slide.html";t=f.read_text(encoding="utf-8")
t,n=re.subn(r'<figure class="topic-visual">[\s\S]*?</figure>','<figure class="topic-visual">\n'+svg+'\n</figure>',t,count=1);assert n==1
t=re.sub(r'<strong>Note:</strong>[^<]*',"<strong>Note:</strong> Schematic paths; 106 ms = EC2 S3 write+read; 0.29 ms = ZeroMQ round trip; CIDR 2019.",t,count=1)
f.write_text(t,encoding="utf-8")
css=f'''
.reveal .slides section#topic-12,#topic-12 .slide-inner{{background:#fff}}
#topic-12 .topic-body{{display:block;height:456px}}
#topic-12 .topic-visual{{height:456px}}
#{sid} .comparison-text{{fill:#111827;font:400 22px "Segoe UI",Arial,sans-serif}}
#{sid} .context{{font-size:18px;fill:#64748b}}
#{sid} .comparison-card{{fill:#fff;stroke:#cbd5e1;stroke-width:1.5}}
#{sid} .card-accent{{fill:none;stroke-width:3;stroke-linecap:round}}
#{sid} .card-accent.storage{{stroke:#b26700}}
#{sid} .card-accent.direct{{stroke:#0f766e}}
#{sid} .case-title{{font-size:23px;font-weight:600}}
#{sid} .method{{font-size:18px;fill:#64748b}}
#{sid} .latency{{font-size:48px;font-weight:600}}
#{sid} .storage{{fill:#9a5b00}}
#{sid} .direct{{fill:#0f766e}}
#{sid} .machine-case{{fill:#f3f6fc;stroke:#647fa7;stroke-width:1.5}}
#{sid} .machine-name{{font-size:20px}}
#{sid} .machine-vent{{fill:none;stroke:#94a3b8;stroke-width:1.3}}
#{sid} .storage-body{{fill:#fff8ed;stroke:#b26700;stroke-width:1.6}}
#{sid} .storage-label{{font-size:21px;fill:#9a5b00}}
#{sid} .communication-edge{{fill:none;stroke-width:2;stroke-linejoin:round}}
#{sid} .communication-edge.storage{{stroke:#b26700}}
#{sid} .communication-edge.direct{{stroke:#0f766e}}
#{sid} .arrow-label{{font-size:16px}}
#{sid} .direct-label{{font-size:20px}}
#{sid} .diagram-caption{{font-size:18px;fill:#64748b}}
#{sid} .evidence{{font-size:21px}}
#{sid} .takeaway{{font-size:21px;font-weight:600}}
#{sid} .ratio{{font-size:34px;font-weight:600}}
#{sid} .ratio-caption{{font-size:17px;fill:#64748b}}
#{sid} .reading-frame{{fill:none;stroke:#64748b;stroke-width:1.6;stroke-opacity:0;pointer-events:none}}
#{sid} .storage-outline{{stroke:#b26700}}
#{sid} .direct-outline{{stroke:#0f766e}}
#{sid} .with-storage .motion-packet{{fill:#b26700}}
#{sid} .without-storage .motion-packet{{fill:#0f766e}}
'''
(d/"styles.css").write_text(css,encoding="utf-8")
(d/"assets/communication-comparison.svg").write_text(svg.replace('<rect width="1152"',"<style>"+css+"</style><rect width=\"1152\"",1),encoding="utf-8")
plans=json.loads((d/"animation.json").read_text(encoding="utf-8"))
plans[1]["cue"]="Ô bên trái: hai máy trao đổi qua S3; phân biệt vai Write và Read."
plans[2]["cue"]="Ô bên phải: hai EC2 truyền trực tiếp qua ZeroMQ."
(d/"animation.json").write_text(json.dumps(plans,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def sec(t,h,v):
 t,n=re.subn(r"(^"+re.escape(h)+r"\s*\n)[\s\S]*?(?=^#{2,3} |\Z)",lambda m:m.group(1)+"\n"+v+"\n\n",t,count=1,flags=re.M);assert n==1;return t
for name,h in [("script.md","### Speaker Script"),("content.md","## Nội dung nói")]:
 f=d/name;t=f.read_text(encoding="utf-8")
 paras=re.split(r"\n\s*\n",t.split(h)[1].split("\n##")[0].strip());assert len(paras)==4
 paras[1]="Ô bên trái minh họa hai máy EC2 trao đổi dữ liệu qua S3: máy A ghi dữ liệu vào storage, máy B đọc dữ liệu ra. S3 nằm giữa đường giao tiếp, nên ứng dụng phải thực hiện những lượt I/O qua dịch vụ này. Con số 106 ms ở trên vẫn là latency của phép đo EC2 I/O write+read trong Table 1; sơ đồ hai máy diễn giải cách giao tiếp, không bổ sung một phép đo end-to-end mới."
 t=sec(t,h,"\n\n".join(paras))
 old_scope="Sơ đồ S3 dùng một EC2 ghi và đọc lại; không gán số 106 ms thành phép đo end-to-end mới giữa hai EC2."
 t=t.replace(old_scope,"Hai máy trong sơ đồ S3 minh họa vai trò ghi và đọc qua storage. 106 ms vẫn là phép đo EC2 I/O write+read của Table 1, không phải một phép đo end-to-end mới giữa hai máy.")
 if name=="script.md":
  t=t.replace("Có storage trung gian: EC2 ghi rồi đọc qua S3, tổng 106 ms.","Ô trái minh họa hai máy ghi/đọc qua S3; 106 ms là phép đo EC2 I/O write+read.")
  t=t.replace("Hai topology hiện lần lượt.","Hai ô và diagram cùng hiện ngay khi vào slide; các nhịp bấm thêm nhãn Write/Read, nhãn ZeroMQ và phần kết luận.")
 f.write_text(t,encoding="utf-8")
f=root/"storyboard.md";t=f.read_text(encoding="utf-8")
s=(d/"script.md").read_text(encoding="utf-8")
def get(h):return s.split(h)[1].split("\n### ")[0].strip()
entry="## Slide 15. Distributed Computing Benchmark\n\n"+get("### Ý nghĩa và mạch lập luận")+"\n\n"+get("### Điều khiển diagram và figure")+"\n\n"+get("### Chuyển động khi giữ slide")+"\n\nNguồn: "+get("### Nguồn và phạm vi")+"\n\n"
t,n=re.subn(r"^## Slide 15\.[\s\S]*?(?=^## Slide 16\.)",entry,t,count=1,flags=re.M);assert n==1;f.write_text(t,encoding="utf-8")
print("Two balanced panels, two EC2 machines in each, compact diagrams and prominent latency.")
