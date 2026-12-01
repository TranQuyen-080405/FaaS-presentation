from pathlib import Path
import json,re,zipfile,html
root=Path(r"D:\QUYEN_LAPTOP\my_desk\HCMUT STUDY K261\Cloud Computing\Seminar\serverless-presentation")
directory=root/"slides/09-architectural-trade-offs"
backup=root/"qa/backups/before-page12-detailed-tradeoffs.zip"
assert not backup.exists(),"Backup already exists; inspect before repeating."
with zipfile.ZipFile(backup,"w",zipfile.ZIP_DEFLATED) as z:
    for f in directory.rglob("*"):
        if f.is_file():z.write(f,f.relative_to(root).as_posix())
    for name in ["index.html","script.md","serverless-computing.pdf","storyboard.md","qa/verify-animations.cjs","diagram-sources.md"]:
        z.write(root/name,name)
sid="detailed-tradeoffs"
colors={"forward":"#0f766e","data":"#b26700","distributed":"#b91c1c","neutral":"#64748b"}
s=[f'<svg id="{sid}" xmlns="http://www.w3.org/2000/svg" width="1152" height="456" viewBox="0 0 1152 456" role="img" aria-labelledby="{sid}-title {sid}-desc">',
f'<title id="{sid}-title">One step forward and two steps back: first-generation FaaS</title>',
f'<desc id="{sid}-desc">Forward: workload drives provider-managed autoscaling of function instances. First step back: remote data travels over the network to isolated function environments, limiting locality and reuse. Second step back: functions without direct addressability coordinate by writing and reading shared storage. This is a schematic synthesis of the CIDR 2019 argument about AWS Lambda in late 2018, not a measured timeline or a description of every current platform.</desc>','<defs>']
for name,color in colors.items():
    s.append(f'<marker id="{sid}-{name}-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10" fill="none" stroke="{color}" stroke-width="1.5"/></marker>')
s+=['</defs>','<rect width="1152" height="456" fill="#fff" aria-hidden="true"/>']
def add(x):s.append(x)
def text(x,y,label,cls="",anchor="middle"):
    add(f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" dominant-baseline="central" class="tradeoff-text {cls}">{html.escape(label)}</text>')
def node(x,y,w,h,label,step,cls="",unitcls="",labelcls=""):
    add(f'<g class="diagram-unit {unitcls}" data-step="{step}"><rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="8" class="diagram-shape scene-node {cls}"/>')
    if label:text(x+w/2,y+h/2,label,labelcls)
    add("</g>")
def edge(d,flow,kind,extra=""):
    add(f'<path d="{d}" class="scene-edge diagram-edge {kind}" data-flow="{flow}" marker-end="url(#{sid}-{kind}-arrow)" {extra}/>')
def storage(x,y,w,h,label,step,kind):
    add(f'<g class="diagram-unit storage-unit" data-step="{step}">')
    add(f'<path d="M{x:g} {y+12:g}V{y+h-12:g}C{x:g} {y+h+4:g} {x+w:g} {y+h+4:g} {x+w:g} {y+h-12:g}V{y+12:g}" class="diagram-shape storage-shape {kind}"/>')
    add(f'<ellipse cx="{x+w/2:g}" cy="{y+12:g}" rx="{w/2:g}" ry="12" class="storage-rim {kind}"/>')
    text(x+w/2,y+h/2+7,label,"storage-label")
    add("</g>")
# The stair marks describe the paper's metaphor, not a numerical score.
for x,kind,label,topic in [(0,"forward","1 bước tiến","Autoscaling"),(396,"data","Bước lùi 1","Data processing"),(792,"distributed","Bước lùi 2","Distributed computing")]:
    if kind=="forward":d=f"M{x+4} 68H{x+26}V46H{x+48}V24H{x+72}"
    else:d=f"M{x+4} 24H{x+26}V46H{x+48}V68H{x+72}"
    add(f'<path d="{d}" class="step-mark {kind}" marker-end="url(#{sid}-{kind}-arrow)"/>')
    text(x+94,29,label,"step-title "+kind,"start")
    text(x+94,66,topic,"scene-title","start")
add('<path d="M378 110V428M774 110V428" class="scene-divider"/>')

# Forward: requests enter provider-managed autoscaling; instances are allocated.
add('<g class="tradeoff-scene scene-forward" data-step="0">')
for i,x in enumerate([28,144,260]):
    node(x,126,72,36,f"Req {i+1}",0,"request",labelcls="small")
    edge(f"M{x+36} 162V180H180V218",f"scale-request-{i}","forward")
add('<rect x="6" y="188" width="348" height="176" rx="12" class="environment forward-environment"/>')
text(20,203,"Provider","small muted","start")
node(78,218,204,48,"Autoscaler",0,"forward","autoscaler-unit")
for i,x in enumerate([28,144,260]):
    edge(f"M180 266V288H{x+36}V310",f"scale-dispatch-{i}","forward")
    node(x,310,72,42,"Fn",0,"compute","function-unit")
text(180,387,"Workload → cấp / thu hồi","effect")
text(180,414,"Provider quản lý tài nguyên","effect forward")
add('</g>')

# Back 1: remote data is shipped to function environments.
add('<g class="tradeoff-scene scene-data fragment" data-step="1" data-fragment-index="0">')
storage(466,118,220,74,"Remote storage",1,"data")
edge("M530 192V216H485V272","shipping-0","data")
edge("M622 192V216H667V272","shipping-1","data")
text(576,235,"Network I/O","small muted")
for x,cx,name in [(410,485,"VM A"),(592,667,"VM B")]:
    add(f'<rect x="{x}" y="248" width="150" height="94" rx="10" class="environment"/>')
    text(x+8,260,name,"tiny muted","start")
    node(cx-55,272,110,46,"Function",1,"compute",labelcls="function-label")
text(576,387,"Data → code qua network","effect")
text(576,414,"Locality / reuse hạn chế","effect data")
add('</g>')

# Back 2: no direct addressability; communication relays via shared storage.
add('<g class="tradeoff-scene scene-distributed fragment" data-step="2" data-fragment-index="1">')
text(972,120,"Không address trực tiếp","small distributed")
node(810,145,116,56,"Fn A",2,"compute")
node(1018,145,116,56,"Fn B",2,"compute")
add('<path d="M926 173H1018" class="blocked-link"/>')
add('<circle cx="972" cy="173" r="14" fill="#fff"/>')
add('<path d="M963 164L981 182M981 164L963 182" class="blocked-cross" data-blocked-link="true"/>')
edge("M868 201V242H926V272","relay-write","distributed")
edge("M1018 272H1076V201","relay-read","distributed")
text(808,240,"Write","small muted","start")
text(1088,240,"Read","small muted","start")
storage(862,272,220,66,"Shared storage",2,"distributed")
text(972,387,"Giao tiếp qua storage","effect")
text(972,414,"Nhiều I/O khi phối hợp","effect distributed")
add('</g>')
add('<g class="history-scope fragment" data-step="3" data-fragment-index="2">')
text(576,444,"Phạm vi: FaaS thế hệ đầu · AWS Lambda cuối 2018","scope")
add('</g></svg>')
svg="\n".join(s)
file=directory/"slide.html";markup=file.read_text(encoding="utf-8")
markup,n=re.subn(r'<div class="topic-body">[\s\S]*?</div>\s*<footer','<div class="topic-body"><figure class="topic-visual">\n'+svg+'\n</figure></div>\n    <footer',markup,count=1)
assert n==1
markup=re.sub(r'<strong>Note:</strong>[^<]*',"<strong>Note:</strong> Schematic synthesis of the paper's argument; AWS Lambda late 2018 / CIDR 2019.",markup,count=1)
file.write_text(markup,encoding="utf-8")
css=f'''
#{sid} .tradeoff-text{{fill:#111827;font:400 21px "Segoe UI",Arial,sans-serif}}
#{sid} .step-title{{font-size:23px;font-weight:600}}
#{sid} .scene-title{{font-size:22px}}
#{sid} .small{{font-size:18px}}
#{sid} .tiny{{font-size:17px}}
#{sid} .function-label{{font-size:20px}}
#{sid} .storage-label{{font-size:20px}}
#{sid} .effect{{font-size:19px}}
#{sid} .scope{{font-size:17px;fill:#475569}}
#{sid} .muted{{fill:#64748b}}
#{sid} .tradeoff-text.forward{{fill:#0f766e}}
#{sid} .tradeoff-text.data{{fill:#9a5b00}}
#{sid} .tradeoff-text.distributed{{fill:#b91c1c}}
#{sid} .scene-node{{fill:#fff;stroke:#94a3b8;stroke-width:1.6}}
#{sid} .scene-node.forward{{fill:#edf6f3;stroke:#0f766e}}
#{sid} .scene-node.compute{{fill:#eff6ff;stroke:#2563eb}}
#{sid} .scene-divider{{fill:none;stroke:#cbd5e1;stroke-width:1.3}}
#{sid} .environment{{fill:none;stroke:#94a3b8;stroke-width:1.5;stroke-dasharray:6 5}}
#{sid} .forward-environment{{stroke:#0f766e}}
#{sid} .scene-edge{{fill:none;stroke-width:1.8;stroke-linejoin:round}}
#{sid} .scene-edge.forward,#{sid} .step-mark.forward{{stroke:#0f766e}}
#{sid} .scene-edge.data,#{sid} .step-mark.data{{stroke:#b26700}}
#{sid} .scene-edge.distributed,#{sid} .step-mark.distributed{{stroke:#b91c1c}}
#{sid} .step-mark{{fill:none;stroke-width:2.8;stroke-linejoin:round}}
#{sid} .storage-shape{{stroke-width:1.8;fill:#fff}}
#{sid} .storage-rim{{stroke-width:1.5}}
#{sid} .storage-shape.data,#{sid} .storage-rim.data{{fill:#fff8ed;stroke:#b26700}}
#{sid} .storage-shape.distributed,#{sid} .storage-rim.distributed{{fill:#fff5f5;stroke:#b91c1c}}
#{sid} .blocked-link{{fill:none;stroke:#94a3b8;stroke-width:1.8;stroke-dasharray:6 4}}
#{sid} .blocked-cross{{fill:none;stroke:#b91c1c;stroke-width:2.4}}
#{sid} .scene-forward .motion-packet{{fill:#0f766e}}
#{sid} .scene-data .motion-packet{{fill:#b26700}}
#{sid} .scene-distributed .motion-packet{{fill:#b91c1c}}
'''
layout='''.reveal .slides section#topic-09,#topic-09 .slide-inner{background:#fff}
#topic-09 .topic-body{display:block;height:456px}
#topic-09 .topic-visual{height:456px}
'''
(directory/"styles.css").write_text("/* Mechanisms behind the paper's one-forward / two-back argument. */\n"+layout+css,encoding="utf-8")
static=svg.replace('<rect width="1152"',"<style>"+css+"</style>\n<rect width=\"1152\"",1)
(directory/"assets/diagram-on-slide.svg").write_text(static,encoding="utf-8")
requests=[f"scale-request-{i}" for i in range(3)]
dispatch=[f"scale-dispatch-{i}" for i in range(3)]
plans=[
 dict(cue="Theo workload qua autoscaler đến các function instance.",paragraphs=[1],focus=".scene-forward",idle=[dict(selector=".scene-forward .diagram-shape",kind="outline",duration=6500,stagger=120,offset=0)],flows=[requests,dispatch]),
 dict(cue="Theo dữ liệu từ remote storage qua network đến code.",paragraphs=[2],focus=".scene-data",idle=[dict(selector=".scene-data .storage-shape",kind="outline",duration=6500,stagger=0,offset=0)],flows=[["shipping-0","shipping-1"]]),
 dict(cue="Phân biệt direct link bị chặn với đường write/read qua storage.",paragraphs=[3],focus=".scene-distributed",idle=[dict(selector=".scene-distributed .storage-shape",kind="outline",duration=6500,stagger=0,offset=0)],flows=[["relay-write"],["relay-read"]]),
 dict(cue="Đối chiếu ba hệ quả và chốt phạm vi FaaS thế hệ đầu.",paragraphs=[4],focus=".tradeoff-scene",emphasis=".history-scope",idle=[dict(selector=".autoscaler-unit>.diagram-shape,.scene-data .storage-shape,.scene-distributed .storage-shape",kind="outline",duration=6500,stagger=180,offset=0)],flows=[requests+["shipping-0","shipping-1","relay-write"],dispatch+["relay-read"]])
]
(directory/"animation.json").write_text(json.dumps(plans,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
speech=[
"Paper One Step Forward, Two Steps Back nhìn nhận autoscaling là một bước tiến quan trọng. Trong cảnh bên trái, workload đi vào autoscaler và provider bố trí các function instance để xử lý. Khi tải thay đổi, chính workload dẫn đến việc cấp phát hoặc thu hồi tài nguyên. Developer giảm phần việc theo dõi, quản lý VM và viết logic cấp phát riêng cho từng application. Các request và instance trong hình chỉ minh họa cơ chế, không phải số đo của một thử nghiệm.",
"Bước lùi thứ nhất là xử lý dữ liệu chưa hiệu quả. Ở cảnh giữa, dữ liệu nằm trong remote storage, còn code của function chạy trong những môi trường tách biệt. Để xử lý, dữ liệu phải đi qua network đến code. Function có lifetime ngắn và không có bảo đảm lần gọi tiếp theo dùng lại cùng VM, nên khả năng giữ và tái sử dụng dữ liệu cục bộ bị hạn chế. Tác giả gọi đây là data-shipping architecture: thường đưa dữ liệu đến code thay vì bố trí computation gần dữ liệu.",
"Bước lùi thứ hai là khó tổ chức distributed computing hiệu quả. Dấu gạch chéo trong cảnh bên phải biểu diễn việc các function trong mô hình tác giả phân tích không được address trực tiếp để gửi message cho nhau. Đường còn lại đi từ Fn A, ghi vào shared storage, rồi Fn B đọc ra. Những giao thức cần trao đổi nhỏ và thường xuyên, như leader election, membership hoặc coordination, phải thực hiện thêm các lượt I/O qua dịch vụ trung gian.",
"Ba cảnh giúp đọc đúng lập luận của paper: giữ lợi ích autoscaling, đồng thời nhận diện trở ngại về locality của dữ liệu và communication giữa các đơn vị tính toán. Đây là phân tích năm 2019, dựa chủ yếu trên AWS Lambda cuối năm 2018. Các giới hạn được đặt trong phạm vi đó. Những slide tiếp theo sẽ tách chúng thành các hạn chế kỹ thuật và benchmark cụ thể để người nghe thấy hệ quả về latency và chi phí."
]
words=["1 bước tiến — Workload → Autoscaler → Function instances; provider quản lý cấp / thu hồi.","Bước lùi 1 — Remote storage → Network I/O → Code; locality / reuse hạn chế.","Bước lùi 2 — Fn A → Write → Shared storage → Read → Fn B; không address trực tiếp.","Phạm vi: FaaS thế hệ đầu, AWS Lambda cuối 2018; bài CIDR 2019."]
def replace_section(t,heading,body):
    out,n=re.subn(r"(^"+re.escape(heading)+r"\s*\n)[\s\S]*?(?=^#{2,3} |\Z)",lambda m:m.group(1)+"\n"+body+"\n\n",t,count=1,flags=re.M)
    assert n==1,heading
    return out
script=(directory/"script.md").read_text(encoding="utf-8")
content=(directory/"content.md").read_text(encoding="utf-8")
script=replace_section(script,"### Nội dung trên slide","\n".join("- "+w for w in words))
content=replace_section(content,"## Chữ trên slide","\n".join("- "+w for w in words))
script=replace_section(script,"### Speaker Script","\n\n".join(speech))
content=replace_section(content,"## Nội dung nói","\n\n".join(speech))
controls="\n\n".join(("Khi vào slide" if i==0 else f"Bấm {i}")+" — "+p["cue"]+f" Đọc đoạn {i+1}." for i,p in enumerate(plans))
script=replace_section(script,"### Điều khiển diagram và figure",controls)
motion="Các cảnh lần lượt hiện theo một bước tiến và hai bước lùi. Dấu chuyển động thể hiện request qua autoscaler, dữ liệu đi từ storage đến code, hoặc đường write/read trung gian. Đường direct link bị gạch chéo không có dấu chuyển động. Viền nhóm đang giải thích được nhấn nhẹ. Hình không mã hóa latency, throughput, số request hoặc một thang điểm tiến/lùi."
script=replace_section(script,"### Chuyển động khi giữ slide",motion)
scope="[C] §1.2, PDF tr. 2; §3, PDF tr. 3.\n\nSơ đồ tự diễn giải từ lập luận của tác giả, không phải một figure kiến trúc có sẵn trong paper. Các VM, request và function instance là minh họa. Phân tích thuộc AWS Lambda cuối năm 2018; không xem đây là mô tả bảo đảm cho mọi platform hiện tại."
script=replace_section(script,"### Nguồn và phạm vi",scope)
content=replace_section(content,"## Nguồn và phạm vi",scope)
(directory/"script.md").write_text(script,encoding="utf-8")
content=content.rstrip()+"\n\n## Diagram chi tiết trên slide\n\n- [Sơ đồ ba cơ chế](assets/diagram-on-slide.svg)\n"
(directory/"content.md").write_text(content,encoding="utf-8")
# Synchronize the storyboard and current source index.
f=root/"storyboard.md";t=f.read_text(encoding="utf-8")
meaning=script.split("### Ý nghĩa và mạch lập luận")[1].split("\n### ")[0].strip()
entry="## Slide 12. One Step Forward, Two Steps Back\n\n"+meaning+"\n\n"+"\n".join(f'- Nhịp {i+1}, đoạn {i+1}: {p["cue"]}' for i,p in enumerate(plans))+"\n\n"+motion+"\n\nNguồn: "+scope+"\n\n"
t,n=re.subn(r"^## Slide 12\.[\s\S]*?(?=^## Slide 13\.)",entry,t,count=1,flags=re.M);assert n==1
f.write_text(t,encoding="utf-8")
f=root/"diagram-sources.md";t=f.read_text(encoding="utf-8")
entry="## Slide 12. One Step Forward, Two Steps Back\n\nNguồn: "+scope+"\n\n[Nội dung và hình](slides/09-architectural-trade-offs/content.md).\n\n"
t,n=re.subn(r"^## Slide 12\.[\s\S]*?(?=^## Slide 13\.)",entry,t,count=1,flags=re.M);assert n==1
f.write_text(t,encoding="utf-8")
f=root/"qa/verify-animations.cjs";t=f.read_text(encoding="utf-8")
assert "'09-architectural-trade-offs'" not in t.split("const expected")[0]
f.write_text(t.replace("const diagramOnly=new Set([","const diagramOnly=new Set(['09-architectural-trade-offs',",1),encoding="utf-8")
print("Expanded page 12 into autoscaling, data shipping and storage-mediated communication scenes.")
