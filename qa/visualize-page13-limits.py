from pathlib import Path
import html,json,re,zipfile
root=Path(r"D:\QUYEN_LAPTOP\my_desk\HCMUT STUDY K261\Cloud Computing\Seminar\serverless-presentation")
directory=root/"slides/10-technical-limitations"
backup=root/"qa/backups/before-page13-limit-visuals.zip"
assert not backup.exists(),"Backup already exists; inspect before repeating."
with zipfile.ZipFile(backup,"w",zipfile.ZIP_DEFLATED) as z:
    for f in directory.rglob("*"):
        if f.is_file():z.write(f,f.relative_to(root).as_posix())
    for name in ["index.html","script.md","serverless-computing.pdf","storyboard.md","diagram-sources.md","qa/verify-animations.cjs"]:
        z.write(root/name,name)
sid="technical-limit-scenes"
colors={"lifetime":"#1d4ed8","io":"#b26700","communication":"#b91c1c","hardware":"#0f766e","neutral":"#64748b"}
s=[f'<svg id="{sid}" xmlns="http://www.w3.org/2000/svg" width="1152" height="456" viewBox="0 0 1152 456" role="img" aria-labelledby="{sid}-title {sid}-desc">',
f'<title id="{sid}-title">Four first-generation FaaS limits, based on CIDR 2019</title>',
f'<desc id="{sid}-desc">AWS Lambda as described for late 2018: an invocation ends at 15 minutes, and local state is not guaranteed for a later invocation; function I/O shares network resources; functions without direct addressability communicate via intermediary storage; CPU and RAM are available but no specialized accelerator allocation API is exposed. The paper cites 538 Mbps for one function and 28.7 Mbps per function for twenty functions. Diagrams are schematic; the bandwidth bars alone encode the cited measurements.</desc>','<defs>']
for k,c in colors.items():
    s.append(f'<marker id="{sid}-{k}-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10" fill="none" stroke="{c}" stroke-width="1.5"/></marker>')
s+=['</defs>','<rect width="1152" height="456" fill="#fff" aria-hidden="true"/>']
def add(t):s.append(t)
def text(x,y,label,cls="",anchor="middle"):
    add(f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" dominant-baseline="central" class="limit-text {cls}">{html.escape(label)}</text>')
def node(x,y,w,h,label,step,kind="",extra="",cls="",labelcls=""):
    add(f'<g class="diagram-unit {cls}" data-step="{step}"><rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="8" class="diagram-shape limit-node {kind} {extra}"/>')
    text(x+w/2,y+h/2,label,labelcls)
    add('</g>')
def edge(d,flow,kind):
    add(f'<path d="{d}" class="limit-edge {kind}" data-flow="{flow}" marker-end="url(#{sid}-{kind}-arrow)"/>')
def storage(x,y,w,h,label,step,kind):
    add(f'<g class="diagram-unit" data-step="{step}">')
    add(f'<path d="M{x:g} {y+10:g}V{y+h-10:g}C{x:g} {y+h+3:g} {x+w:g} {y+h+3:g} {x+w:g} {y+h-10:g}V{y+10:g}" class="diagram-shape storage-body {kind}"/>')
    add(f'<ellipse cx="{x+w/2:g}" cy="{y+10:g}" rx="{w/2:g}" ry="10" class="storage-rim {kind}"/>')
    text(x+w/2,y+h/2+5,label,"storage-label")
    add('</g>')
def blocked(d,cx,cy,cls=""):
    add(f'<path d="{d}" class="blocked-link {cls}"/>')
    add(f'<circle cx="{cx:g}" cy="{cy:g}" r="12" fill="#fff"/>')
    add(f'<path d="M{cx-8:g} {cy-8:g}L{cx+8:g} {cy+8:g}M{cx+8:g} {cy-8:g}L{cx-8:g} {cy+8:g}" class="blocked-cross {cls}"/>')
# Flat quadrants keep the mechanisms readable without a grid of text boxes.
for x,y,label,kind in [(0,16,"01  Limited lifetimes","lifetime"),(592,16,"02  I/O bottlenecks","io"),(0,256,"03  Communication through storage","communication"),(592,256,"04  No specialized hardware","hardware")]:
    text(x,y,label,"scene-heading "+kind,"start")
add('<path d="M576 36V452M0 230H1152" class="scene-divider"/>')

# 1: a stopped invocation and a later call on an uncertain environment.
add('<g class="limit-scene scene-lifetime" data-step="0">')
add(f'<path d="M16 84H554" class="time-axis" marker-end="url(#{sid}-neutral-arrow)"/>')
node(16,62,244,44,"Invocation 1",0,"lifetime")
node(344,62,200,44,"Invocation 2",0,"lifetime")
add('<path d="M260 50V112" class="lifetime-deadline"/>')
add('<circle cx="260" cy="84" r="9" class="deadline-stop"/>')
text(16,123,"0","tiny muted","start")
text(260,123,"15 min","small danger")
text(444,123,"Lần gọi sau","tiny muted")
node(16,142,220,40,"VM A: local state",0,"lifetime",labelcls="small")
node(344,142,200,40,"VM khác: ? ",0,"uncertain","state-uncertain",labelcls="small")
add('<path d="M236 162H344" class="uncertain-link"/>')
add('<circle cx="290" cy="162" r="12" fill="#fff"/>')
text(290,162,"?","question")
text(280,205,"Local state không được bảo đảm","effect")
add('</g>')

# 2: a shared network path and two faithfully scaled quoted bandwidth values.
add('<g class="limit-scene scene-io fragment" data-step="1" data-fragment-index="0">')
storage(608,58,128,56,"Storage",1,"io")
edge("M736 86H794","io-input","io")
node(794,70,120,32,"Network",1,"io","network-shared",labelcls="small")
edge("M914 86H962V72H1016","io-fn-a","io")
edge("M914 86H962V114H1016","io-fn-b","io")
node(1016,56,120,32,"Fn A",1,"compute",labelcls="small")
node(1016,98,120,32,"Fn B",1,"compute",labelcls="small")
text(676,132,"Mbps / function","tiny muted","start")
for y,count,value,label in [(158,1,538,"538"),(194,20,28.7,"28,7")]:
    add(f'<g class="bandwidth-measurement" data-function-count="{count}" data-mbps="{value}">')
    text(608,y,f"{count} Fn","small","start")
    add(f'<rect x="676" y="{y-9}" width="{320*value/538:.6f}" height="18" rx="4" class="bandwidth-bar"/>')
    text(676+320*value/538+14,y,label,"bandwidth-value","start")
    add('</g>')
add('</g>')

# 3: direct peer addressing is unavailable; write/read through a shared service remains.
add('<g class="limit-scene scene-communication fragment" data-step="2" data-fragment-index="1">')
text(276,289,"Không địa chỉ trực tiếp","tiny danger")
node(16,294,120,46,"Fn A",2,"compute")
node(416,294,120,46,"Fn B",2,"compute")
blocked("M136 317H416",276,317,"peer-blocked")
edge("M76 340V398H198","communication-write","communication")
edge("M362 398H476V340","communication-read","communication")
text(90,365,"Write","tiny muted","start")
text(490,365,"Read","tiny muted","start")
storage(198,370,164,58,"Storage",2,"communication")
text(280,443,"Thêm write + read để phối hợp","effect")
add('</g>')

# 4: resource access is CPU/RAM; the accelerator allocation route is blocked.
add('<g class="limit-scene scene-hardware fragment" data-step="3" data-fragment-index="2">')
edge("M688 326V278H912V294","hardware-cpu","hardware")
edge("M688 326V278H1076V294","hardware-ram","hardware")
node(608,326,160,60,"Function",3,"compute")
node(854,294,116,50,"CPU",3,"hardware","cpu-resource")
node(1016,294,120,50,"RAM",3,"hardware","ram-resource")
blocked("M768 356H806V402H854",830,402,"gpu-blocked")
node(854,376,282,52,"GPU / accelerator",3,"unavailable")
text(872,443,"Không API chọn accelerator","effect")
add('</g></svg>')
svg="\n".join(s)
f=directory/"slide.html";markup=f.read_text(encoding="utf-8")
markup,n=re.subn(r'<div class="topic-body">[\s\S]*?</div>\s*<footer','<div class="topic-body"><figure class="topic-visual">\n'+svg+'\n</figure></div>\n    <footer',markup,count=1);assert n==1
markup=re.sub(r'<strong>Note:</strong>[^<]*',"<strong>Note:</strong> AWS Lambda late 2018 / CIDR 2019; bandwidth values cited by [C]; mechanisms are schematic.",markup,count=1)
f.write_text(markup,encoding="utf-8")
css=f'''
#{sid} .limit-text{{fill:#111827;font:400 21px "Segoe UI",Arial,sans-serif}}
#{sid} .scene-heading{{font-size:23px;font-weight:600}}
#{sid} .small{{font-size:18px}}
#{sid} .tiny{{font-size:17px}}
#{sid} .effect{{font-size:18px}}
#{sid} .storage-label{{font-size:18px}}
#{sid} .muted{{fill:#64748b}}
#{sid} .danger{{fill:#b91c1c}}
#{sid} .question{{fill:#1d4ed8;font-size:23px;font-weight:600}}
#{sid} .bandwidth-value{{font-size:22px;font-weight:600;fill:#9a5b00}}
#{sid} .scene-heading.lifetime{{fill:#1d4ed8}}
#{sid} .scene-heading.io{{fill:#9a5b00}}
#{sid} .scene-heading.communication{{fill:#b91c1c}}
#{sid} .scene-heading.hardware{{fill:#0f766e}}
#{sid} .scene-divider{{fill:none;stroke:#cbd5e1;stroke-width:1.3}}
#{sid} .limit-node{{fill:#fff;stroke:#94a3b8;stroke-width:1.6}}
#{sid} .limit-node.lifetime,#{sid} .limit-node.compute{{fill:#eff6ff;stroke:#2563eb}}
#{sid} .limit-node.uncertain{{fill:#f8fafc;stroke:#64748b;stroke-dasharray:5 4}}
#{sid} .limit-node.io{{fill:#fff8ed;stroke:#b26700}}
#{sid} .limit-node.hardware{{fill:#edf6f3;stroke:#0f766e}}
#{sid} .limit-node.unavailable{{fill:#f8fafc;stroke:#94a3b8}}
#{sid} .time-axis{{fill:none;stroke:#94a3b8;stroke-width:1.4}}
#{sid} .lifetime-deadline{{fill:none;stroke:#b91c1c;stroke-width:3}}
#{sid} .deadline-stop{{fill:#b91c1c}}
#{sid} .uncertain-link{{fill:none;stroke:#94a3b8;stroke-width:1.5;stroke-dasharray:5 4}}
#{sid} .limit-edge{{fill:none;stroke-width:1.8;stroke-linejoin:round}}
#{sid} .limit-edge.io{{stroke:#b26700}}
#{sid} .limit-edge.communication{{stroke:#b91c1c}}
#{sid} .limit-edge.hardware{{stroke:#0f766e}}
#{sid} .storage-body,#{sid} .storage-rim{{stroke-width:1.6}}
#{sid} .storage-body.io,#{sid} .storage-rim.io{{fill:#fff8ed;stroke:#b26700}}
#{sid} .storage-body.communication,#{sid} .storage-rim.communication{{fill:#fff5f5;stroke:#b91c1c}}
#{sid} .bandwidth-bar{{fill:#c9831d}}
#{sid} .blocked-link{{fill:none;stroke:#94a3b8;stroke-width:1.6;stroke-dasharray:6 4}}
#{sid} .blocked-cross{{fill:none;stroke:#b91c1c;stroke-width:2.4}}
#{sid} .scene-io .motion-packet{{fill:#b26700}}
#{sid} .scene-communication .motion-packet{{fill:#b91c1c}}
#{sid} .scene-hardware .motion-packet{{fill:#0f766e}}
'''
layout='''.reveal .slides section#topic-10,#topic-10 .slide-inner{background:#fff}
#topic-10 .topic-body{display:block;height:456px}
#topic-10 .topic-visual{height:456px}
'''
(directory/"styles.css").write_text("/* Four source-grounded limit mechanisms, shown as a visual storyboard. */\n"+layout+css,encoding="utf-8")
static=svg.replace('<rect width="1152"',"<style>"+css+"</style>\n<rect width=\"1152\"",1)
(directory/"assets/diagram-on-slide.svg").write_text(static,encoding="utf-8")
plans=[
 dict(cue="Đọc mốc 15 phút, invocation sau và dấu hỏi của local state.",paragraphs=[1],focus=".scene-lifetime",idle=[dict(selector=".lifetime-deadline,.state-uncertain",kind="outline",duration=6500,stagger=180,offset=0)]),
 dict(cue="Theo network dùng chung rồi đọc hai bandwidth trên mỗi function.",paragraphs=[2],focus=".scene-io",idle=[dict(selector=".network-shared",kind="outline",duration=6500,stagger=0,offset=0)],flows=[["io-input"],["io-fn-a","io-fn-b"]]),
 dict(cue="Theo đường ghi và đọc qua storage; đường trực tiếp bị chặn.",paragraphs=[3],focus=".scene-communication",idle=[dict(selector=".scene-communication .storage-body",kind="outline",duration=6500,stagger=0,offset=0)],flows=[["communication-write"],["communication-read"]]),
 dict(cue="Đọc CPU/RAM và đường GPU bị chặn; chốt phạm vi 2018/2019.",paragraphs=[4],focus=".scene-hardware",idle=[dict(selector=".cpu-resource,.ram-resource,.blocked-cross.gpu-blocked",kind="outline",duration=6500,stagger=180,offset=0)],flows=[["hardware-cpu","hardware-ram"]])
]
(directory/"animation.json").write_text(json.dumps(plans,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
speech=[
"Giới hạn đầu tiên là limited lifetimes. Trong mô tả AWS Lambda cuối năm 2018 của paper, một invocation kết thúc khi chạm giới hạn 15 phút. Timeline phía trên đánh dấu điểm dừng đó. Khi có một invocation tiếp theo, platform không bảo đảm nó chạy trên cùng VM. Vì thế, dấu hỏi giữa hai ô state thể hiện việc application không được dựa vào local state còn nguyên từ lần gọi trước; nó không khẳng định mọi lần gọi đều mất state.",
"Giới hạn thứ hai là I/O bottleneck. Dữ liệu đi từ storage qua network dùng chung đến các function. Hai thanh phía dưới giữ đúng số liệu được paper trích dẫn: bandwidth trung bình 538 Mbps với một function, còn 28,7 Mbps trên mỗi function khi có 20 function trong cấu hình được khảo sát. Các function vẽ phía trên chỉ minh họa việc dùng chung đường mạng. Kết quả lịch sử này cho thấy thêm compute không tự bảo đảm mỗi function nhận thêm bandwidth tương ứng.",
"Giới hạn thứ ba là communication through slow storage. Hai function ở hình dưới không có đường address trực tiếp trong mô hình tác giả phân tích; dấu gạch chéo đánh dấu hạn chế đó. Fn A phải ghi vào storage trung gian, rồi Fn B đọc dữ liệu ra. Vì vậy, những thao tác phối hợp cần nhiều message nhỏ và thường xuyên phải thực hiện thêm các lượt write và read qua dịch vụ trung gian.",
"Giới hạn cuối là khả năng dùng specialized hardware. Sơ đồ cho thấy function làm việc với CPU và RAM, trong khi đường chọn GPU hoặc accelerator bị chặn vì mô hình lúc đó không cung cấp API cấp phát những tài nguyên này. Paper còn lưu ý lựa chọn CPU và RAM có quan hệ với nhau trong Lambda. Cả bốn cảnh đều thuộc bối cảnh nghiên cứu cuối 2018/2019; chúng giúp giải thích khả năng giữ state, truyền dữ liệu, phối hợp và chọn tài nguyên của FaaS thế hệ đầu."
]
words=["Limited lifetimes: mốc 15 phút; invocation sau không được bảo đảm dùng lại local state.","I/O bottlenecks: network dùng chung; 1 Fn 538 Mbps, 20 Fn 28,7 Mbps/function theo nghiên cứu được [C] dẫn.","Communication: Fn A → Write → Storage → Read → Fn B; direct link bị chặn.","Hardware: Function → CPU/RAM; không có API chọn GPU/accelerator trong mô hình được nghiên cứu."]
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
motion="Bốn cơ chế hiện lần lượt theo lời nói. Timeline và local state được dẫn đọc bằng viền nhấn; những luồng I/O, storage và CPU/RAM có dấu di chuyển. Đường direct link và đường GPU bị chặn không có dấu di chuyển. Hai thanh bandwidth giữ nguyên số và độ dài; chuyển động không mô phỏng tốc độ truyền hay thời gian thực."
script=replace_section(script,"### Chuyển động khi giữ slide",motion)
scope="[C] §3, PDF tr. 3.\n\nMốc 15 phút, các hạn chế và bandwidth thuộc mô tả AWS Lambda cuối năm 2018 / bài CIDR 2019. Bandwidth 538 Mbps và 28,7 Mbps/function được [C] trích dẫn từ nghiên cứu [27]. Các topology còn lại là sơ đồ diễn giải, không phải phép đo hoặc figure gốc của paper."
script=replace_section(script,"### Nguồn và phạm vi",scope)
content=replace_section(content,"## Nguồn và phạm vi",scope)
(directory/"script.md").write_text(script,encoding="utf-8")
content=content.rstrip()+"\n\n## Diagram giới hạn trên slide\n\n- [Bốn cơ chế giới hạn](assets/diagram-on-slide.svg)\n"
(directory/"content.md").write_text(content,encoding="utf-8")
(directory/"data").mkdir(exist_ok=True)
data=dict(source="[C] Section 3, PDF page 3, citing [27] for bandwidth",context="AWS Lambda late 2018; CIDR 2019",invocation_limit_minutes=15,bandwidth=[dict(function_count=1,mbps_per_function=538),dict(function_count=20,mbps_per_function=28.7)],scale_max_mbps=538)
(directory/"data/technical-limit-values.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
for filename,include_story in [("storyboard.md",True),("diagram-sources.md",False)]:
    f=root/filename;t=f.read_text(encoding="utf-8")
    entry="## Slide 13. Technical Limitations\n\n"
    if include_story:
        meaning=script.split("### Ý nghĩa và mạch lập luận")[1].split("\n### ")[0].strip()
        entry+=meaning+"\n\n"+"\n".join(f'- Nhịp {i+1}, đoạn {i+1}: {p["cue"]}' for i,p in enumerate(plans))+"\n\n"+motion+"\n\n"
    entry+="Nguồn: "+scope+"\n\n"
    if not include_story:entry+="[Nội dung và hình](slides/10-technical-limitations/content.md).\n\n"
    t,n=re.subn(r"^## Slide 13\.[\s\S]*?(?=^## Slide 14\.)",entry,t,count=1,flags=re.M);assert n==1
    f.write_text(t,encoding="utf-8")
f=root/"qa/verify-animations.cjs";t=f.read_text(encoding="utf-8")
assert "'10-technical-limitations'" not in t.split("const expected")[0]
f.write_text(t.replace("const diagramOnly=new Set([","const diagramOnly=new Set(['10-technical-limitations',",1),encoding="utf-8")
print("Page 13: visual lifetime, shared-network bandwidth, storage relay and blocked accelerator access.")
