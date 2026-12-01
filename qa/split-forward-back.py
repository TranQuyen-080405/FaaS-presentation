from pathlib import Path
import json,re,zipfile,html
root=Path(r"D:\QUYEN_LAPTOP\my_desk\HCMUT STUDY K261\Cloud Computing\Seminar\serverless-presentation")
a=root/"slides/09-architectural-trade-offs";b=root/"slides/10-technical-limitations"
backup=root/"qa/backups/before-forward-some-back.zip";assert not backup.exists()
with zipfile.ZipFile(backup,"w",zipfile.ZIP_DEFLATED) as z:
 for folder in [a,b]:
  for f in folder.rglob("*"):
   if f.is_file():z.write(f,f.relative_to(root).as_posix())
 for n in ["index.html","script.md","serverless-computing.pdf","storyboard.md","diagram-sources.md","slides/content-map.json"]:z.write(root/n,n)
sid="one-step-forward"
s=[f'<svg id="{sid}" xmlns="http://www.w3.org/2000/svg" width="1152" height="456" viewBox="0 0 1152 456" role="img" aria-labelledby="{sid}-title {sid}-desc">',
f'<title id="{sid}-title">One Step Forward: workload-driven autoscaling</title>',
f'<desc id="{sid}-desc">Requests drive a provider-managed autoscaler which allocates and deallocates function execution environments. Developers focus on application logic rather than manually managing VM capacity. Instance counts and motion are schematic, not measurements.</desc>',
f'<defs><marker id="{sid}-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10" fill="none" stroke="#0f766e" stroke-width="1.5"/></marker></defs>',
'<rect width="1152" height="456" fill="#fff" aria-hidden="true"/>',
f'<path d="M4 70H38V26H84" class="step-up" marker-end="url(#{sid}-arrow)"/>']
def add(v):s.append(v)
def text(x,y,label,cls="",anchor="middle"):
 add(f'<text x="{x:g}" y="{y:g}" dominant-baseline="central" text-anchor="{anchor}" class="forward-text {cls}">{html.escape(label)}</text>')
def node(x,y,w,h,label,step,cls=""):
 add(f'<g class="diagram-unit {cls}" data-step="{step}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" class="diagram-shape forward-node {cls}"/>')
 text(x+w/2,y+h/2,label)
 add('</g>')
def edge(path,name):
 add(f'<path d="{path}" class="forward-edge" data-flow="{name}" marker-end="url(#{sid}-arrow)"/>')
text(108,32,"Autoscaling","focus-title","start")
text(108,70,"Workload dẫn dắt cấp / thu hồi tài nguyên","subtitle","start")
add('<g class="workload-group" data-step="0">')
for i,y in enumerate([126,208,290]):node(24,y,208,56,f"Request {i+1}",0,"request")
add('</g>')
add('<g class="provider-group fragment" data-step="1" data-fragment-index="0">')
add('<rect x="308" y="104" width="820" height="270" rx="14" class="provider-boundary"/>')
text(332,125,"Provider-managed compute","provider-caption","start")
for i,y in enumerate([154,236,318]):edge(f"M232 {y}H280V236H356",f"workload-{i}")
node(356,202,244,68,"Autoscaler",1,"autoscaler")
add('</g>')
add('<g class="instance-group fragment" data-step="2" data-fragment-index="1">')
for i,y in enumerate([164,238,312]):
 edge(f"M600 236H650V{y+24}H716",f"capacity-{i}")
 node(716,y,372,48,f"Function instance {chr(65+i)}",2,"function")
add('</g>')
add('<g class="benefit-group fragment" data-step="3" data-fragment-index="2">')
text(24,416,"Developer tập trung vào logic","benefit","start")
text(1128,416,"Provider lo provisioning / scaling","benefit provider-ink","end")
add('</g></svg>')
svg="\n".join(s)
f=a/"slide.html";t=f.read_text(encoding="utf-8")
t=t.replace("One Step Forward, Two Steps Back","One Step Forward")
t,n=re.subn(r'<figure class="topic-visual">[\s\S]*?</figure>','<figure class="topic-visual">\n'+svg+'\n</figure>',t,count=1);assert n==1
t=t.replace("§1.2, PDF tr. 2; §3, PDF tr. 3.","§1.1–1.2, PDF tr. 1–2.")
f.write_text(t,encoding="utf-8")
css=f'''
.reveal .slides section#topic-09,#topic-09 .slide-inner{{background:#fff}}
#topic-09 .topic-body{{display:block;height:456px}}
#topic-09 .topic-visual{{height:456px}}
#{sid} .forward-text{{fill:#111827;font:400 23px "Segoe UI",Arial,sans-serif}}
#{sid} .focus-title{{font-size:29px;font-weight:600;fill:#0f766e}}
#{sid} .subtitle{{font-size:21px;fill:#475569}}
#{sid} .provider-caption{{font-size:19px;fill:#0f766e}}
#{sid} .benefit{{font-size:23px;font-weight:600}}
#{sid} .provider-ink{{fill:#0f766e}}
#{sid} .forward-node{{fill:#fff;stroke:#94a3b8;stroke-width:1.7}}
#{sid} .forward-node.autoscaler{{fill:#edf6f3;stroke:#0f766e}}
#{sid} .forward-node.function{{fill:#eff6ff;stroke:#2563eb}}
#{sid} .provider-boundary{{fill:none;stroke:#0f766e;stroke-width:1.7;stroke-dasharray:7 6}}
#{sid} .step-up{{fill:none;stroke:#0f766e;stroke-width:3;stroke-linejoin:round}}
#{sid} .forward-edge{{fill:none;stroke:#0f766e;stroke-width:1.8;stroke-linejoin:round}}
#topic-09 .motion-packet{{fill:#0f766e}}
'''
(a/"styles.css").write_text(css,encoding="utf-8")
(a/"assets/diagram-on-slide.svg").write_text(svg.replace('<rect width="1152"',"<style>"+css+"</style><rect width=\"1152\"",1),encoding="utf-8")
plans=[
 dict(cue="Nhìn workload và phân biệt autoscaling với việc cấp phát thủ công.",paragraphs=[1],focus=".workload-group",idle=[dict(selector=".workload-group .diagram-shape",kind="outline",duration=6500,stagger=120,offset=0)]),
 dict(cue="Theo workload tới autoscaler do provider vận hành.",paragraphs=[2],focus=".provider-group",idle=[dict(selector=".autoscaler>.diagram-shape",kind="outline",duration=6500,stagger=0,offset=0)],flows=[[f"workload-{i}" for i in range(3)]]),
 dict(cue="Theo provider bố trí execution environments và điều chỉnh capacity.",paragraphs=[3],focus=".instance-group",idle=[dict(selector=".instance-group .diagram-shape",kind="outline",duration=6500,stagger=120,offset=0)],flows=[[f"capacity-{i}" for i in range(3)]]),
 dict(cue="Chốt lợi ích giảm quản lý VM; chuyển sang các giới hạn ở trang sau.",paragraphs=[4],focus=".provider-group,.instance-group",idle=[dict(selector=".autoscaler>.diagram-shape,.instance-group .diagram-shape",kind="outline",duration=6500,stagger=120,offset=0)],flows=[[f"workload-{i}" for i in range(3)],[f"capacity-{i}" for i in range(3)]])
]
(a/"animation.json").write_text(json.dumps(plans,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
speech=[
"Paper One Step Forward, Two Steps Back nhìn nhận autoscaling là một bước tiến của cloud programming. Điểm tác giả nhấn mạnh là workload tự dẫn dắt việc phân bổ tài nguyên. Khái niệm này đi xa hơn việc người dùng có thể tự tăng hoặc giảm số VM bằng thao tác thủ công hay script riêng cho từng application.",
"Trong hình, các request đại diện cho workload đi vào phần provider quản lý. Autoscaler là khối điều phối được vẽ ở mức khái quát để thể hiện trách nhiệm đó. Khi nhu cầu thay đổi, provider xử lý việc cấp phát và thu hồi execution environment thay vì yêu cầu developer trực tiếp theo dõi và điều chỉnh từng VM.",
"Các function instance bên phải minh họa phần năng lực thực thi được provider bố trí. Khi cần thêm capacity, platform có thể bổ sung môi trường; khi không còn cần, platform có thể thu hồi hoặc quản lý chúng theo lifecycle policy. Số instance và tốc độ chuyển động trong hình chỉ minh họa cơ chế, không phải ngưỡng hoặc latency scaling đã đo.",
"Lợi ích là developer tập trung hơn vào logic ứng dụng, còn provider đảm nhận provisioning và scaling. Đây là bước tiến mà tác giả muốn giữ lại khi phát triển serverless. Sang trang tiếp theo, ta gom những trở ngại còn lại thành bốn giới hạn kỹ thuật để xem vì sao autoscaling vẫn chưa đủ cho mọi dạng workload."
]
meaning="Trang này chỉ giải thích bước tiến autoscaling: workload dẫn dắt cấp phát/thu hồi tài nguyên, provider quản lý execution environment và developer giảm việc quản lý VM thủ công. Những giới hạn được tập trung ở trang Some Steps Back kế tiếp."
words=["One Step Forward — Autoscaling.","Workload → Provider-managed autoscaler → Function instances.","Developer tập trung logic; provider lo provisioning và scaling."]
motion="Các request, autoscaler và execution environment hiện theo từng nhịp. Dấu chuyển động nối workload với provider rồi tới các instance; viền nhấn tiếp tục khi giữ slide. Hình không mã hóa tốc độ scaling, latency hoặc số instance đo được."
scope="[C] §1.1–1.2, PDF tr. 1–2.\n\nOne Step Forward là cách đặt trọng tâm cho lợi ích autoscaling trong phần trình bày này. Paper gốc có tên One Step Forward, Two Steps Back. Sơ đồ tự diễn giải; số request/instance và chuyển động là minh họa."
def sec(t,h,v):
 t,n=re.subn(r"(^"+re.escape(h)+r"\s*\n)[\s\S]*?(?=^#{2,3} |\Z)",lambda m:m.group(1)+"\n"+v+"\n\n",t,count=1,flags=re.M);assert n==1;return t
for name,sp,mh,wh in [("script.md","### Speaker Script","### Ý nghĩa và mạch lập luận","### Nội dung trên slide"),("content.md","## Nội dung nói","## Ý nghĩa","## Chữ trên slide")]:
 f=a/name;t=f.read_text(encoding="utf-8");t=re.sub(r"^# .*","# One Step Forward",t,count=1)
 for h,v in [(sp,"\n\n".join(speech)),(mh,meaning),(wh,"\n".join("- "+w for w in words)),("### Nguồn và phạm vi" if name=="script.md" else "## Nguồn và phạm vi",scope)]:t=sec(t,h,v)
 if name=="script.md":
  controls="\n\n".join(("Khi vào slide" if i==0 else f"Bấm {i}")+" — "+p["cue"]+f" Đọc đoạn {i+1}." for i,p in enumerate(plans))
  t=sec(t,"### Điều khiển diagram và figure",controls);t=sec(t,"### Chuyển động khi giữ slide",motion)
 f.write_text(t,encoding="utf-8")
# Page 13 retains exactly the four limit mechanisms; only its framing changes.
f=b/"slide.html";t=f.read_text(encoding="utf-8").replace('<h1 id="title-topic-10">Technical Limitations</h1>','<h1 id="title-topic-10">Some Steps Back</h1>')
t=t.replace("Four first-generation FaaS limits, based on CIDR 2019","Some Steps Back: four first-generation FaaS limits, based on CIDR 2019")
f.write_text(t,encoding="utf-8")
f=b/"assets/diagram-on-slide.svg";t=f.read_text(encoding="utf-8").replace("Four first-generation FaaS limits, based on CIDR 2019","Some Steps Back: four first-generation FaaS limits, based on CIDR 2019");f.write_text(t,encoding="utf-8")
back_meaning="Trang này gom các bước lùi vào bốn giới hạn kỹ thuật mà paper phân tích: lifetime/local state, I/O, communication và specialized hardware. Đây là phần tiếp nối duy nhất sau lợi ích autoscaling ở trang trước; mỗi giới hạn được minh họa bằng cơ chế và hệ quả."
for name,head in [("script.md","### Ý nghĩa và mạch lập luận"),("content.md","## Ý nghĩa")]:
 f=b/name;t=f.read_text(encoding="utf-8");t=re.sub(r"^# .*","# Some Steps Back",t,count=1);t=sec(t,head,back_meaning)
 t=t.replace("Giới hạn đầu tiên là limited lifetimes.","Sau bước tiến autoscaling, ta xét bốn giới hạn kỹ thuật của mô hình trong paper. Giới hạn đầu tiên là limited lifetimes.",1)
 f.write_text(t,encoding="utf-8")
mapping=root/"slides/content-map.json";rows=json.loads(mapping.read_text(encoding="utf-8"))
for row in rows:
 if row["folder"]==a.name:row["title"]="One Step Forward";row["sources"]="[C] §1.1–1.2, PDF tr. 1–2"
 if row["folder"]==b.name:row["title"]="Some Steps Back"
mapping.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
for filename in ["storyboard.md","diagram-sources.md"]:
 f=root/filename;t=f.read_text(encoding="utf-8")
 for page,folder,title in [(12,a,"One Step Forward"),(13,b,"Some Steps Back")]:
  script=(folder/"script.md").read_text(encoding="utf-8")
  def get(h):return script.split(h)[1].split("\n### ")[0].strip()
  entry=f"## Slide {page:02}. {title}\n\n"
  if filename=="storyboard.md":entry+=get("### Ý nghĩa và mạch lập luận")+"\n\n"+get("### Điều khiển diagram và figure")+"\n\n"+get("### Chuyển động khi giữ slide")+"\n\n"
  entry+="Nguồn: "+get("### Nguồn và phạm vi")+"\n\n"
  if filename=="diagram-sources.md":entry+=f"[Nội dung và hình](slides/{folder.name}/content.md).\n\n"
  t,n=re.subn(rf"^## Slide {page:02}\.[\s\S]*?(?=^## Slide {page+1:02}\.)",entry,t,count=1,flags=re.M);assert n==1
 f.write_text(t,encoding="utf-8")
print("Page 12: One Step Forward. Page 13: Some Steps Back, four limits retained.")
