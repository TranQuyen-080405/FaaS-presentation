from pathlib import Path
import json,re,zipfile,html
root=Path(r"D:\QUYEN_LAPTOP\my_desk\HCMUT STUDY K261\Cloud Computing\Seminar\serverless-presentation")
d=root/"slides/08-service-model-comparison"
backup=root/"qa/backups/before-page11-three-models.zip"
assert not backup.exists()
with zipfile.ZipFile(backup,"w",zipfile.ZIP_DEFLATED) as z:
 for f in d.rglob("*"):
  if f.is_file():z.write(f,f.relative_to(root).as_posix())
 for n in ["index.html","script.md","serverless-computing.pdf","storyboard.md","diagram-sources.md"]:z.write(root/n,n)
sid="three-service-models"
s=[f'<svg id="{sid}" xmlns="http://www.w3.org/2000/svg" width="1152" height="456" viewBox="0 0 1152 456" role="img" aria-labelledby="{sid}-title {sid}-desc">',
f'<title id="{sid}-title">IaaS, PaaS and FaaS: deployment unit and management responsibilities</title>',
f'<desc id="{sid}-desc">Blue identifies developer-managed artifacts and configuration; teal identifies provider-operated layers. IaaS uses a VM and user-managed application, runtime and guest OS above provider infrastructure. PaaS deploys an application onto a managed runtime, OS and infrastructure. FaaS deploys individual functions onto provider-managed runtime and execution environments. This is a conceptual summary of the survey, not a price ranking.</desc>',
f'<defs><marker id="{sid}-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10" fill="none" stroke="#64748b" stroke-width="1.5"/></marker></defs>',
'<rect width="1152" height="456" fill="#fff" aria-hidden="true"/>',
'<path d="M374 4V418M778 4V418" class="model-divider"/>']
def add(v):s.append(v)
def text(x,y,label,cls="",anchor="middle"):
 add(f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" dominant-baseline="central" class="model-text {cls}">{html.escape(label)}</text>')
def node(x,y,w,h,label,step,owner,cls=""):
 add(f'<g class="diagram-unit {owner}" data-step="{step}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" class="diagram-shape layer-node {owner}"/>')
 text(x+w/2,y+h/2,label,cls)
 add('</g>')
def edge(path,name):
 add(f'<path d="{path}" class="deployment-edge" data-flow="{name}" marker-end="url(#{sid}-arrow)"/>')
for x,model,unit in [(0,"IaaS","VM / infrastructure"),(404,"PaaS","Application"),(808,"FaaS","Function")]:
 text(x+172,20,model,"model-title")
 text(x+172,56,"Triển khai: "+unit,"unit-label")
# IaaS: user-managed guest layers inside a VM.
add('<g class="service-model iaas-model" data-model="IaaS" data-step="0">')
add('<rect x="16" y="96" width="312" height="178" rx="10" class="owner-boundary developer"/>')
text(32,114,"VM","boundary-label developer-ink","start")
node(40,132,264,44,"Application",0,"developer")
node(40,196,264,44,"Runtime + guest OS",0,"developer","small")
edge("M172 274V308","iaas-infrastructure")
node(16,308,312,78,"Physical infrastructure",0,"provider","small")
text(172,411,"Quản VM, OS và runtime","caption")
add('</g>')
# PaaS: application deployed on a provider-operated platform.
add('<g class="service-model paas-model fragment" data-model="PaaS" data-step="1" data-fragment-index="0">')
add('<rect x="420" y="196" width="312" height="190" rx="10" class="owner-boundary provider"/>')
text(440,212,"Platform","boundary-label provider-ink","start")
edge("M576 176V240","paas-deploy")
node(420,112,312,64,"Application",1,"developer")
node(444,240,264,50,"Runtime + OS",1,"provider")
node(444,318,264,50,"Infrastructure",1,"provider")
text(576,411,"Deploy app lên platform","caption")
add('</g>')
# FaaS: functions deployed independently to managed execution environments.
add('<g class="service-model faas-model fragment" data-model="FaaS" data-step="2" data-fragment-index="1">')
add('<rect x="824" y="196" width="312" height="190" rx="10" class="owner-boundary provider"/>')
text(844,212,"Platform","boundary-label provider-ink","start")
for i,x in enumerate([824,933,1042]):
 edge(f"M{x+47} 176V184H980V240",f"faas-deploy-{i+1}")
 node(x,112,94,64,f"Fn {i+1}",2,"developer","small")
node(848,240,264,50,"Managed runtime",2,"provider","small")
node(848,318,264,50,"Execution environments",2,"provider","small")
text(980,411,"Provider bố trí / scale function","caption")
add('</g>')
# Responsibility legend is visible throughout; the summary arrives last.
for x,label,color in [(16,"Developer","#2563eb"),(208,"Provider","#0f766e")]:
 add(f'<rect x="{x}" y="431" width="18" height="18" rx="3" fill="{color}"/>')
 text(x+29,440,label,"legend","start")
add('<g class="model-summary fragment" data-step="3" data-fragment-index="2">')
text(1136,440,"VM → Application → Function","summary","end")
add('</g></svg>')
svg="\n".join(s)
f=d/"slide.html";t=f.read_text(encoding="utf-8")
t,n=re.subn(r'<figure class="topic-visual">[\s\S]*?</figure>','<figure class="topic-visual">\n'+svg+'\n</figure>',t,count=1);assert n==1
t=re.sub(r'<strong>Note:</strong>[^<]*',"<strong>Note:</strong> Conceptual responsibility split; deployment units differ; no universal cost ranking.",t,count=1)
f.write_text(t,encoding="utf-8")
css=f'''
.reveal .slides section#topic-08,#topic-08 .slide-inner{{background:#fff}}
#topic-08 .topic-body{{display:block;height:456px}}
#topic-08 .topic-visual{{height:456px}}
#{sid} .model-text{{fill:#111827;font:400 22px "Segoe UI",Arial,sans-serif}}
#{sid} .model-title{{font-size:28px;font-weight:600}}
#{sid} .unit-label{{font-size:19px;fill:#475569}}
#{sid} .boundary-label{{font-size:18px}}
#{sid} .small{{font-size:20px}}
#{sid} .caption{{font-size:19px}}
#{sid} .legend{{font-size:18px}}
#{sid} .summary{{font-size:22px;font-weight:600;fill:#1d4ed8}}
#{sid} .developer-ink{{fill:#1d4ed8}}
#{sid} .provider-ink{{fill:#0f766e}}
#{sid} .layer-node{{stroke-width:1.7}}
#{sid} .layer-node.developer{{fill:#eff6ff;stroke:#2563eb}}
#{sid} .layer-node.provider{{fill:#edf6f3;stroke:#0f766e}}
#{sid} .owner-boundary{{stroke-width:1.7;stroke-dasharray:7 5}}
#{sid} .owner-boundary.developer{{fill:#f7faff;stroke:#2563eb}}
#{sid} .owner-boundary.provider{{fill:#f6fbf9;stroke:#0f766e}}
#{sid} .model-divider{{fill:none;stroke:#cbd5e1;stroke-width:1.3}}
#{sid} .deployment-edge{{fill:none;stroke:#64748b;stroke-width:1.7;stroke-linejoin:round}}
#topic-08 .motion-packet{{fill:#2563eb}}
'''
(d/"styles.css").write_text(css,encoding="utf-8")
(d/"assets/diagram-on-slide.svg").write_text(svg.replace('<rect width="1152"',"<style>"+css+"</style><rect width=\"1152\"",1),encoding="utf-8")
plans=[]
for i,(name,cue) in enumerate([("iaas","IaaS: triển khai VM và quản lý các lớp guest OS/runtime/application."),("paas","PaaS: triển khai application lên platform do provider vận hành."),("faas","FaaS: triển khai từng function; provider bố trí môi trường thực thi.")]):
 flows=[["iaas-infrastructure"]] if i==0 else [["paas-deploy"]] if i==1 else [["faas-deploy-1","faas-deploy-2","faas-deploy-3"]]
 plans.append(dict(cue=cue,paragraphs=[i+1],focus="."+name+"-model",idle=[dict(selector="."+name+"-model .diagram-shape",kind="outline",duration=6500,stagger=120,offset=0)],flows=flows))
plans.append(dict(cue="Đọc hai màu trách nhiệm và chốt đơn vị VM → application → function.",paragraphs=[4],focus=".service-model",idle=[dict(selector=".service-model .diagram-shape",kind="outline",duration=6500,stagger=120,offset=0)]))
(d/"animation.json").write_text(json.dumps(plans,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
speech=[
"Điểm đầu tiên để phân biệt ba mô hình là đơn vị developer triển khai và phần môi trường phải quản lý. Với IaaS, hình dùng VM làm ví dụ cho infrastructure resource. Developer quản lý application, runtime và guest OS trong VM; provider vận hành hạ tầng vật lý bên dưới. Vì vậy, cột này để các lớp bên trong VM cùng màu xanh dương.",
"Với PaaS, developer triển khai một application lên platform. Application vẫn là phần developer xây dựng, còn runtime, OS và các lớp hạ tầng bên dưới được platform cung cấp và vận hành. Khung xanh lá thể hiện phần provider quản lý. Sự khác biệt với IaaS nằm ở việc developer làm việc ở mức application thay vì trực tiếp quản lý toàn bộ môi trường trong VM.",
"Với FaaS, đơn vị triển khai nhỏ hơn là từng function. Ba ô Fn minh họa các function được cung cấp độc lập, rồi chạy trên managed runtime và execution environment do provider bố trí. Developer tập trung vào logic cùng cách kích hoạt function; provider phụ trách provisioning và scaling của môi trường thực thi. Các ô không biểu diễn một placement cố định trên host.",
"Hai màu tóm tắt trách nhiệm trong mô hình: xanh dương cho phần developer quản lý hoặc cung cấp, xanh lá cho các lớp provider vận hành. Mạch VM, application rồi function cho thấy sự thay đổi về đơn vị triển khai và mức kiểm soát trực tiếp. Đây là bản so sánh abstraction, không đủ để kết luận mô hình nào luôn rẻ hơn; đánh giá chi phí và hiệu năng vẫn cần cùng workload, điều kiện và yêu cầu phục vụ."
]
words=["IaaS: VM / infrastructure; developer quản application, runtime và guest OS.","PaaS: application; provider vận hành platform, runtime/OS và infrastructure.","FaaS: function; provider bố trí runtime và execution environments.","Màu xanh dương: Developer; xanh lá: Provider. Đơn vị VM → Application → Function."]
def sec(t,h,b):
 t,n=re.subn(r"(^"+re.escape(h)+r"\s*\n)[\s\S]*?(?=^#{2,3} |\Z)",lambda m:m.group(1)+"\n"+b+"\n\n",t,count=1,flags=re.M);assert n==1;return t
for name,h in [("script.md","### Speaker Script"),("content.md","## Nội dung nói")]:
 f=d/name;t=f.read_text(encoding="utf-8");t=sec(t,h,"\n\n".join(speech))
 t=sec(t,"### Nội dung trên slide" if name=="script.md" else "## Chữ trên slide","\n".join("- "+w for w in words))
 if name=="script.md":
  controls="\n\n".join(("Khi vào slide" if i==0 else f"Bấm {i}")+" — "+p["cue"]+f" Đọc đoạn {i+1}." for i,p in enumerate(plans))
  t=sec(t,"### Điều khiển diagram và figure",controls)
 f.write_text(t,encoding="utf-8")
f=root/"storyboard.md";t=f.read_text(encoding="utf-8")
script=(d/"script.md").read_text(encoding="utf-8")
def get(h):return script.split(h)[1].split("\n### ")[0].strip()
entry="## Slide 11. Serverless vs. IaaS & PaaS\n\n"+get("### Ý nghĩa và mạch lập luận")+"\n\n"+get("### Điều khiển diagram và figure")+"\n\n"+get("### Chuyển động khi giữ slide")+"\n\nNguồn: "+get("### Nguồn và phạm vi")+"\n\n"
t,n=re.subn(r"^## Slide 11\.[\s\S]*?(?=^## Slide 12\.)",entry,t,count=1,flags=re.M);assert n==1;f.write_text(t,encoding="utf-8")
print("Page 11 now compares deployment units and developer/provider layers in three columns.")
