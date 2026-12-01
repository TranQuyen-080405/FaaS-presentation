from pathlib import Path
import html,json,re,zipfile
root=Path(r"D:\QUYEN_LAPTOP\my_desk\HCMUT STUDY K261\Cloud Computing\Seminar\serverless-presentation")
parts=[
 dict(number=1,folder="01-part-01-overview",before="01-serverless-abstraction",title="Understanding Serverless Computing",lines=["Understanding","Serverless Computing"],subtitle="Từ abstraction đến cách function được thực thi.",color="#1d4ed8",fill="#eff6ff",
 sources="[D] §1–2; [B] §3.1–3.3; [A] §3.1–3.3.",
 meaning="Slide mở đầu phần I, đặt trọng tâm vào mô hình lập trình và cách platform thực thi function. Sơ đồ bên phải nối event, function trong sandbox và backend services để người nghe có một mạch đọc trước khi đi vào abstraction, serving architecture, concurrency và lifecycle.",
 speech=[
 "Phần đầu xây dựng cách hiểu về serverless từ góc nhìn của developer và platform. Developer cung cấp logic ứng dụng và các trigger, còn provider quản lý môi trường thực thi. Sơ đồ bên phải tóm tắt mối liên hệ giữa event, function và backend services.",
 "Từ mạch đó, chúng ta lần lượt xem abstraction FaaS/BaaS, đường thực thi request, isolation, concurrency và vòng đời environment. Khi hiểu các thành phần này phối hợp như thế nào, ta sẽ có cơ sở để phân tích những giới hạn và chi phí ở phần sau."
 ],words=["PART 01 — Understanding Serverless Computing","Từ abstraction đến cách function được thực thi.","Event / Request → Function trong Sandbox → Backend services."],
 flows=[["part-01-event"],["part-01-backend"]]),
 dict(number=2,folder="08-part-02-overview",before="08-service-model-comparison",title="Cost Analysis & Architectural Trade-offs",lines=["Cost Analysis &","Architectural Trade-offs"],subtitle="Kiến trúc, tài nguyên tính phí và những đánh đổi.",color="#9a5d00",fill="#fff7ed",
 sources="[C] §3; [A] §2–3; [B] §5.1–5.4; [D] §5.",
 meaning="Slide mở đầu phần II, chuyển từ cách hệ thống vận hành sang các giới hạn kiến trúc và cách hình thành chi phí. Sơ đồ đặt billable resources giữa architecture và cost, đồng thời nêu vai trò của unit prices cùng fees. Đây là bản đồ nội dung, không phải công thức tính giá hoặc kết luận xếp hạng provider.",
 speech=[
 "Sau khi đã hiểu đường thực thi function, phần hai xét những đánh đổi mà cách tổ chức đó tạo ra. Chúng ta đối chiếu serverless với các mô hình cloud khác, rồi xem các giới hạn về dữ liệu, state và communication trước khi đi vào chi phí.",
 "Sơ đồ bên phải nối kiến trúc với lượng tài nguyên được tính phí, rồi đến chi phí khi kết hợp đơn giá và các khoản phí. Theo mạch này, ta sẽ phân biệt actual usage với billable resources, đọc các benchmark đúng điều kiện và tránh suy ra tổng hóa đơn chỉ từ một hệ số tài nguyên."
 ],words=["PART 02 — Cost Analysis & Architectural Trade-offs","Kiến trúc, tài nguyên tính phí và những đánh đổi.","Architecture → Billable resources → Cost; kết hợp unit prices và fees."],
 flows=[["part-02-resources"],["part-02-cost"]]),
 dict(number=3,folder="20-part-03-overview",before="20-cpu-overallocation",title="Modern Serverless Optimization",lines=["Modern Serverless","Optimization"],subtitle="Scheduling và tối ưu ở phía provider, phía ứng dụng.",color="#0f766e",fill="#edf6f3",
 sources="[A] §4–5; [B] §9; [C] §4; [D] §6.",
 meaning="Slide mở đầu phần III, nối các vấn đề hiệu năng và chi phí với cơ chế OS scheduling và những quyết định tối ưu. Hai nhánh provider và user hướng về cost/latency để phân biệt nơi có thể can thiệp. Sơ đồ không khẳng định mọi kỹ thuật đều cải thiện đồng thời hai mục tiêu.",
 speech=[
 "Phần cuối đi xuống tầng OS để giải thích những hành vi mà CPU allocation danh nghĩa chưa mô tả đầy đủ. Chúng ta sẽ xem overallocation, scheduling granularity và quantization, rồi dùng các quan sát đó để hiểu những lựa chọn tối ưu.",
 "Sơ đồ bên phải phân biệt hai phía có thể đưa ra quyết định: provider tổ chức scheduling và tài nguyên, còn user lựa chọn cấu hình cùng cách tổ chức workload. Các hướng tối ưu cần được đánh giá cùng cost, latency và khả năng dự đoán hiệu năng; sau đó, bài trình bày sẽ nối đến các hướng nghiên cứu tiếp theo."
 ],words=["PART 03 — Modern Serverless Optimization","Scheduling và tối ưu ở phía provider, phía ứng dụng.","Provider / Scheduling và User / Configuration → Cost / Latency."],
 flows=[["part-03-provider","part-03-user"]])
]
backup=root/"qa/backups/before-part-dividers.zip"
assert not backup.exists(), "Backup already exists; inspect before repeating."
for p in parts:assert not (root/"slides"/p["folder"]).exists(),p["folder"]
update_files=["slides/manifest.json","slides/content-map.json","index.html","script.md","serverless-computing.pdf","README.md","design.md","storyboard.md","diagram-sources.md","shared/script-intro.md","shared/layout.html","qa/verify-animations.cjs","qa/verify-page02.cjs","qa/verify-reference-diagrams.cjs"]
with zipfile.ZipFile(backup,"w",zipfile.ZIP_DEFLATED) as z:
    for name in update_files:
        f=root/name
        if f.exists():z.write(f,name)
order=json.loads((root/"slides/manifest.json").read_text(encoding="utf-8"))
assert len(order)==25

common_css="""
.reveal .slides section@,@ .slide-inner{background:#fff}
@ .part-body{grid-column:1/-1;grid-row:1/span 2;display:grid;grid-template-columns:640px 432px;gap:80px;align-items:center;min-width:0}
@ .part-title-block{min-width:0}
@ .part-label{color:ACCENT;font:600 20px/28px var(--font);letter-spacing:2px;margin:0 0 24px}
@ h1{font:600 52px/64px var(--font);letter-spacing:-1px;margin:0;text-transform:none}
@ h1 span{color:ACCENT}
@ .part-subtitle{font:400 23px/32px var(--font);color:var(--muted);max-width:600px;margin-top:24px}
@ .part-visual{width:432px;height:360px;margin:0;justify-self:end}
@ .part-visual svg{width:100%;height:100%;display:block;overflow:visible}
@ .slide-footer{grid-row:3}
@ .slide-footer p{font-size:13px;line-height:17px}
@ .diagram-unit .diagram-shape{fill:#fff;stroke:#94a3b8;stroke-width:1.8}
@ .diagram-unit.accent .diagram-shape{fill:TINT;stroke:ACCENT}
@ .diagram-unit.compute .diagram-shape{fill:#eff6ff;stroke:#2563eb}
@ .diagram-unit.handler .diagram-shape{fill:#edf6f3;stroke:#0f766e}
@ .part-visual text{fill:#111827;font:400 22px "Segoe UI",Arial,sans-serif}
@ .part-visual .mini-label{fill:#475569;font-size:18px}
@ .part-visual .small-label{fill:#475569;font-size:17px}
@ .part-sandbox{fill:none;stroke:#64748b;stroke-width:1.6;stroke-dasharray:7 6}
@ .part-edge{fill:none;stroke:ACCENT;stroke-width:2;stroke-linejoin:round}
@ .motion-packet{fill:ACCENT}
@.present .part-title-block{animation:slide-heading-enter 400ms ease-out both}
@.present .part-visual{animation:diagram-enter 550ms ease-out both}
@media(prefers-reduced-motion:reduce){@ .part-title-block,@ .part-visual{animation:none!important;transform:none!important}}
@media print{@ .part-title-block,@ .part-visual{animation:none!important;transform:none!important}}
html.print-pdf @ .part-title-block,html.print-pdf @ .part-visual{animation:none!important;transform:none!important}
"""
def text(x,y,label,cls="",anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" dominant-baseline="central" class="{cls}">{html.escape(label)}</text>'
def node(x,y,w,h,label,kind="",sub=None):
    middle=y+h/2
    labels=text(x+w/2,middle,label) if sub is None else text(x+w/2,middle-13,label)+text(x+w/2,middle+15,sub,"mini-label")
    return f'<g class="diagram-unit {kind}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" class="diagram-shape"/>{labels}</g>'
def edge(p,d,name):
    return f'<path d="{d}" class="part-edge" data-flow="{name}" marker-end="url(#part-{p:02}-arrow)"/>'
for p in parts:
    n=p["number"]; sid=f"part-{n:02}"
    directory=root/"slides"/p["folder"];(directory/"assets").mkdir(parents=True)
    svg=[f'<svg id="{sid}-diagram" xmlns="http://www.w3.org/2000/svg" width="432" height="360" viewBox="0 0 432 360" role="img" aria-labelledby="{sid}-diagram-title {sid}-diagram-desc">',
    f'<title id="{sid}-diagram-title">{html.escape(p["title"])}</title><desc id="{sid}-diagram-desc">{html.escape(p["words"][-1])}</desc>',
    f'<defs><marker id="{sid}-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10" fill="none" stroke="{p["color"]}" stroke-width="1.5"/></marker></defs>']
    if n==1:
        svg += [node(104,20,224,54,"Event / Request"),edge(1,"M216 74V164","part-01-event"),
        '<rect x="50" y="112" width="332" height="142" rx="12" class="part-sandbox"/>',text(70,132,"Sandbox","mini-label","start"),
        node(104,164,224,60,"Function","accent"),edge(1,"M216 224V288","part-01-backend"),node(74,288,284,54,"Backend services","handler")]
    elif n==2:
        svg += [node(74,20,284,60,"Architecture"),edge(2,"M216 80V146","part-02-resources"),node(44,146,344,64,"Billable resources","accent"),
        edge(2,"M216 210V286","part-02-cost"),text(232,248,"Unit prices + fees","small-label","start"),node(84,286,264,58,"Cost","accent")]
    else:
        svg += [node(8,66,196,76,"Provider","compute","Scheduling"),node(228,66,196,76,"User","handler","Configuration"),
        edge(3,"M106 142V210H216V266","part-03-provider"),edge(3,"M326 142V210H216V266","part-03-user"),node(74,266,284,64,"Cost / Latency","accent")]
    svg.append("</svg>"); svg="\n".join(svg)
    headline=html.escape(p["lines"][0])+'<br><span>'+html.escape(p["lines"][1])+'</span>'
    markup=f'''<section class="deck-slide part-divider" id="{sid}" data-section-divider="true" data-part="{n}" data-duration="15" aria-labelledby="title-{sid}">
  <div class="slide-inner">
    <div class="part-body">
      <header class="part-title-block">
        <p class="part-label">PART {n:02}</p>
        <h1 id="title-{sid}">{headline}</h1>
        <p class="part-subtitle" lang="vi">{html.escape(p["subtitle"])}</p>
      </header>
      <figure class="part-visual">
{svg}
      </figure>
    </div>
    <footer class="slide-footer"><p><strong>Source:</strong> {html.escape(p["sources"])}</p><span class="page-number">{{{{slide_number}}}} / {{{{slide_count}}}}</span></footer>
  </div>
  {{{{speaker_notes}}}}
</section>
'''
    css=common_css.replace("@media","MEDIA_TOKEN").replace("@","#"+sid).replace("MEDIA_TOKEN","@media").replace("ACCENT",p["color"]).replace("TINT",p["fill"])
    (directory/"slide.html").write_text(markup,encoding="utf-8")
    (directory/"styles.css").write_text(css,encoding="utf-8")
    cue=dict(cue=f'Giới thiệu phạm vi phần {n}; bấm tiếp để vào slide nội dung.',paragraphs=[1,2],focus=".diagram-unit",
        idle=[dict(selector=".diagram-shape",kind="outline",duration=6500,stagger=180,offset=0)],flows=p["flows"])
    (directory/"animation.json").write_text(json.dumps([cue],ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    script=f'# {p["title"]}\n\n**Loại slide:** Mở đầu Part {n:02}.\n\n### Ý nghĩa và mạch lập luận\n\n{p["meaning"]}\n\n### Nội dung trên slide\n\n'+"\n".join("- "+w for w in p["words"])+"\n\n### Speaker Script\n\n"+"\n\n".join(p["speech"])
    script+="\n\n### Điều khiển diagram và figure\n\nKhi vào slide — Giới thiệu chủ đề và sơ đồ tổng quan, đọc đoạn 1–2. Bấm tiếp một lần để vào slide nội dung đầu tiên của part.\n\n### Chuyển động khi giữ slide\n\nSơ đồ hiện cùng tiêu đề khi chuyển vào slide. Viền các thành phần được nhấn nhẹ và dấu di chuyển theo chiều mũi tên. Không có bước reveal bổ sung; chuyển động không biểu diễn số liệu hoặc thời gian đo được.\n\n### Nguồn và phạm vi\n\n"+p["sources"]+"\n\nSơ đồ tóm tắt các quan hệ và nhóm nội dung đã được trình bày trong project; không thêm benchmark hoặc số liệu mới.\n"
    (directory/"script.md").write_text(script,encoding="utf-8")
    content=f'# {p["title"]}\n\n## Ý nghĩa\n\n{p["meaning"]}\n\n## Nội dung nói\n\n'+"\n\n".join(p["speech"])+"\n\n## Nguồn và phạm vi\n\n"+p["sources"]+"\n\n## Diagram\n\n- [Sơ đồ tổng quan](assets/part-overview.svg)\n"
    (directory/"content.md").write_text(content,encoding="utf-8")
    static_css=f'''#{sid}-diagram text{{fill:#111827;font:400 22px "Segoe UI",Arial,sans-serif}}
#{sid}-diagram .mini-label{{fill:#475569;font-size:18px}}#{sid}-diagram .small-label{{fill:#475569;font-size:17px}}
#{sid}-diagram .diagram-shape{{fill:#fff;stroke:#94a3b8;stroke-width:1.8}}
#{sid}-diagram .accent .diagram-shape{{fill:{p["fill"]};stroke:{p["color"]}}}
#{sid}-diagram .compute .diagram-shape{{fill:#eff6ff;stroke:#2563eb}}
#{sid}-diagram .handler .diagram-shape{{fill:#edf6f3;stroke:#0f766e}}
#{sid}-diagram .part-sandbox{{fill:none;stroke:#64748b;stroke-width:1.6;stroke-dasharray:7 6}}
#{sid}-diagram .part-edge{{fill:none;stroke:{p["color"]};stroke-width:2;stroke-linejoin:round}}
'''
    static=svg.replace("</defs>","</defs><style>"+static_css+"</style>",1)
    (directory/"assets/part-overview.svg").write_text(static,encoding="utf-8")
    order.insert(order.index(p["before"]),p["folder"])
(root/"slides/manifest.json").write_text(json.dumps(order,indent=2)+"\n",encoding="utf-8")
assert len(order)==28
mapping=json.loads((root/"slides/content-map.json").read_text(encoding="utf-8"))
for p in parts:
    mapping.append(dict(folder=p["folder"],section=f'part-{p["number"]:02}',part=p["number"],role="part-divider",title=p["title"],sources=p["sources"],assets=["part-overview.svg"]))
mapping.sort(key=lambda r:order.index(r["folder"]))
for row in mapping:row["page"]=order.index(row["folder"])+1
(root/"slides/content-map.json").write_text(json.dumps(mapping,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

# Update deck guidance and indices from current per-slide sources.
f=root/"README.md"; t=f.read_text(encoding="utf-8")
t=t.replace("**1 slide giới thiệu nhóm + 24 slide nội dung**","**1 slide giới thiệu nhóm + 3 slide mở đầu part + 24 slide nội dung**")
t=t.replace("đủ 25 trang","đủ 28 trang")
t=t.replace("Diagram hiện theo bốn nhịp giải thích.","Ba slide mở đầu part ở trang 2, 10 và 23 hiện trọn sơ đồ ngay khi vào; bấm một lần để đến nội dung. Diagram trong các slide nội dung hiện theo bốn nhịp giải thích.")
f.write_text(t,encoding="utf-8")
f=root/"design.md";t=f.read_text(encoding="utf-8").replace("1 slide giới thiệu và 24 slide nội dung theo ba phần.","1 slide giới thiệu, 3 slide mở đầu part và 24 slide nội dung theo ba phần. Slide mở đầu part đặt tiêu đề bên trái và sơ đồ nhỏ bên phải, trên nền trắng.")
f.write_text(t,encoding="utf-8")
f=root/"shared/script-intro.md";t=f.read_text(encoding="utf-8")
t=t.replace("hai ý ngắn để chiếu","nội dung hiển thị")
t=t.replace("Mỗi slide nội dung có bốn nhịp theo bốn đoạn lời nói.","Ba slide mở đầu part có hai đoạn dẫn nhập và hiện trọn sơ đồ trong một nhịp; bấm một lần để vào nội dung. Mỗi slide nội dung có bốn nhịp theo bốn đoạn lời nói.")
f.write_text(t,encoding="utf-8")
f=root/"shared/layout.html";t=f.read_text(encoding="utf-8").replace("24 topics in three parts, research figures","24 topics and three part openers, research figures")
f.write_text(t,encoding="utf-8")
def section(script,heading):
    m=re.search(r"^"+re.escape(heading)+r"\s*\n([\s\S]*?)(?=^#{2,3} |\Z)",script,re.M)
    return m.group(1).strip() if m else ""
story=["# Storyboard và animation theo kịch bản","","Bản 28 slide: 1 bìa, 3 slide mở đầu part và 24 slide nội dung. Slide mở đầu part hiện trọn sơ đồ trong một nhịp; slide nội dung có bốn nhịp theo bốn đoạn lời nói.",""]
sources=["# Nguồn hình của bản 28 slide","","Mỗi thư mục slide có content.md, script.md và assets/. Các hình PNG nguồn được giữ nguyên. Các sơ đồ tổng quan part là bản tóm tắt các nội dung trong project. Biểu đồ billable resources thể hiện các hệ số mean trong [A] §2.3; Figure 2–3 gốc vẫn được giữ trong assets.",""]
for i,folder in enumerate(order):
    directory=root/"slides"/folder;s=(directory/"script.md").read_text(encoding="utf-8");title=s.splitlines()[0][2:]
    plans=json.loads((directory/"animation.json").read_text(encoding="utf-8"))
    story += [f"## Slide {i+1:02}. {title}","",section(s,"### Ý nghĩa và mạch lập luận"),""]
    story += [f'- Nhịp {j+1}, đoạn {", ".join(map(str,p["paragraphs"]))}: {p["cue"]}' for j,p in enumerate(plans)]
    story += ["",section(s,"### Chuyển động khi giữ slide"),"","Nguồn: "+section(s,"### Nguồn và phạm vi"),""]
    if i:
        sources += [f"## Slide {i+1:02}. {title}","","Nguồn: "+section(s,"### Nguồn và phạm vi"),"",f"[Nội dung và hình](slides/{folder}/content.md).",""]
(root/"storyboard.md").write_text("\n".join(story)+"\n",encoding="utf-8")
(root/"diagram-sources.md").write_text("\n".join(sources)+"\n",encoding="utf-8")

# Keep verification valid when new section openers change slide indices.
f=root/"qa/verify-animations.cjs";t=f.read_text(encoding="utf-8")
t=t.replace("const expected=order.map(folder=>{","const diagramOnly=new Set(['01-serverless-abstraction','03-execution-flow','04-request-serving-architectures','06-concurrency-model','08-service-model-comparison','15-billable-resource-inflation']);\nconst expected=order.map(folder=>{")
t=t.replace("return {folder,speech,paragraphs:","const divider=/^\\d{2}-part-0[123]-overview$/.test(folder);\n const intro=folder==='00-introduction';\n return {folder,speech,divider,points:intro||divider||diagramOnly.has(folder)?0:2,paragraphCount:intro?3:divider?2:4,paragraphs:")
t=t.replace("const stages=i===0?1:4;","const stages=i===0||expected[i].divider?1:4;")
t=t.replace("'h1,.lede,.topic-points li,.slide-footer p,.page-number'","'h1,.lede,.part-label,.part-subtitle,.topic-points li,.slide-footer p,.page-number'")
t=t.replace("if(i>0&&result.points!==([1,3,4,6,8,15].includes(i)?0:2))","if(result.points!==expected[i].points)")
t=t.replace("if(i&&e.paragraphs.length!==4)","if(e.paragraphs.length!==e.paragraphCount)")
t=t.replace("await page.evaluate(i=>deck.slide(i,0,2),i);","await page.evaluate(([i,f])=>deck.slide(i,0,f),[i,expected[i].divider?-1:2]);")
t=t.replace("await page.evaluate(()=>deck.slide(3,0,2));","await page.evaluate(i=>deck.slide(i,0,2),order.indexOf('03-execution-flow'));")
old="""await page.keyboard.press('ArrowRight');await page.waitForTimeout(50);
 await page.keyboard.press('ArrowRight');await page.waitForTimeout(50);
 const reveal=await page.evaluate(()=>deck.getIndices().h===1&&deck.getIndices().f===0);"""
new="""await page.keyboard.press('ArrowRight');await page.waitForTimeout(50);
 const opener=await page.evaluate(()=>deck.getCurrentSlide().id==='part-01'&&deck.getCurrentSlide().querySelectorAll('.fragment').length===0);
 await page.keyboard.press('ArrowRight');await page.waitForTimeout(50);
 const contentEntry=await page.evaluate(()=>deck.getCurrentSlide().id==='topic-01'&&deck.getIndices().f===-1);
 await page.keyboard.press('ArrowRight');await page.waitForTimeout(50);
 const reveal=await page.evaluate(()=>deck.getCurrentSlide().id==='topic-01'&&deck.getIndices().f===0);"""
assert old in t
t=t.replace(old,new).replace("const end=await page.evaluate(()=>deck.getIndices().h===24);","const end=await page.evaluate(n=>deck.getIndices().h===n-1,order.length);")
t=t.replace("const controls={home,reveal,back,notes,end};","const controls={home,opener,contentEntry,reveal,back,notes,end};")
t=t.replace("await page.waitForFunction(()=>document.querySelectorAll('.pdf-page').length===25);","await page.waitForFunction(n=>document.querySelectorAll('.pdf-page').length===n,order.length);")
f.write_text(t,encoding="utf-8")
# Other focused checks use stable IDs after insertion.
f=root/"qa/verify-page02.cjs"
if f.exists():
    t=f.read_text(encoding="utf-8")
    t=t.replace("deck.slide(1,0,step-1)","deck.slide([...document.querySelectorAll('section.deck-slide')].findIndex(s=>s.id==='topic-01'),0,step-1)")
    t=t.replace("deck.slide(1,0,-1)","deck.slide([...document.querySelectorAll('section.deck-slide')].findIndex(s=>s.id==='topic-01'),0,-1)")
    t=t.replace("deck.slide(2,0,-1)","deck.slide([...document.querySelectorAll('section.deck-slide')].findIndex(s=>s.id==='topic-02'),0,-1)")
    t=t.replace("length===25","length===28").replace("pages===25","pages===28")
    f.write_text(t,encoding="utf-8")
f=root/"qa/verify-reference-diagrams.cjs"
if f.exists():
    t=f.read_text(encoding="utf-8")
    t=t.replace("const failures=[],checks=[];","const order=JSON.parse(fs.readFileSync(path.join(root,'slides','manifest.json'),'utf8'));\nfor(const t of targets)t.page=order.indexOf(t.folder)+1;\nconst failures=[],checks=[];")
    t=t.replace("deck.slide(4,0,2)","deck.slide([...document.querySelectorAll('section.deck-slide')].findIndex(s=>s.id==='topic-04'),0,2)")
    t=t.replace("deck.slide(15,0,2)","deck.slide([...document.querySelectorAll('section.deck-slide')].findIndex(s=>s.id==='topic-15'),0,2)")
    f.write_text(t,encoding="utf-8")
print(json.dumps({"slides":len(order),"part_openers":[{"page":order.index(p["folder"])+1,"title":p["title"]} for p in parts],"backup":str(backup)}))
