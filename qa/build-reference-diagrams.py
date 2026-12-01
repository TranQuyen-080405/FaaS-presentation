from pathlib import Path
import html, json, re, zipfile
root = Path(r"D:\QUYEN_LAPTOP\my_desk\HCMUT STUDY K261\Cloud Computing\Seminar\serverless-presentation")
folders = ["03-execution-flow","04-request-serving-architectures","06-concurrency-model","08-service-model-comparison","15-billable-resource-inflation"]
backup = root/"qa/backups/before-reference-diagrams.zip"
assert not backup.exists(), "Backup already exists; do not overwrite."
with zipfile.ZipFile(backup,"w",zipfile.ZIP_DEFLATED) as z:
    for folder in folders:
        for f in (root/"slides"/folder).rglob("*"):
            if f.is_file(): z.write(f,f.relative_to(root).as_posix())
    for name in ["index.html","script.md","serverless-computing.pdf","qa/verify-animations.cjs"]:
        f=root/name
        if f.exists():z.write(f,name)

BASE = """
@ .ref-text{fill:#111827;font:400 22px "Segoe UI",Arial,sans-serif}
@ .ref-title{font-weight:600}
@ .ref-small{font-size:19px}
@ .ref-tiny{font-size:17px}
@ .ref-node,@ .ref-frame{fill:#fff;stroke:#94a3b8;stroke-width:1.8}
@ .ref-frame{stroke-width:1.5}
@ .ref-node.compute{fill:#eff6ff;stroke:#2563eb}
@ .ref-node.handler{fill:#f0fdf4;stroke:#059669}
@ .ref-node.shared{fill:#fffaf2;stroke:#b26700}
@ .ref-node.fn-blue{fill:#dbeafe;stroke:#2563eb}
@ .ref-node.fn-amber{fill:#fef3c7;stroke:#b26700}
@ .ref-node.warm{fill:#fff7f7;stroke:#c62828}
@ .ref-node.cold{fill:#eff6ff;stroke:#2563eb}
@ .ref-text.warm{fill:#b91c1c}
@ .ref-text.cold,@ .ref-text.blue{fill:#1d4ed8}
@ .ref-dashed{fill:none;stroke:#64748b;stroke-width:1.8;stroke-dasharray:8 6}
@ .ref-edge{fill:none;stroke:#64748b;stroke-width:1.8;stroke-linejoin:round}
@ .ref-edge.blue{stroke:#2563eb;stroke-width:2.2}
@ .ref-rule{fill:none;stroke:#cbd5e1;stroke-width:1.2}
@ .app-1{fill:#eff6ff;stroke:#2563eb}
@ .app-2{fill:#f0fdf4;stroke:#059669}
@ .app-3{fill:#fff7ed;stroke:#d97706}
@ .ref-text.app-key-1{fill:#1d4ed8}
@ .ref-text.app-key-2{fill:#047857}
@ .ref-text.app-key-3{fill:#b45309}
"""
class Diagram:
    def __init__(self, sid, title, desc):
        self.sid=sid; self.css=BASE.replace("@", "#"+sid)
        self.parts=[f'<svg id="{sid}" xmlns="http://www.w3.org/2000/svg" width="1152" height="456" viewBox="0 0 1152 456" role="img" aria-labelledby="{sid}-title {sid}-desc">',
            f'<title id="{sid}-title">{html.escape(title)}</title><desc id="{sid}-desc">{html.escape(desc)}</desc>',
            f'<defs><marker id="{sid}-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10" fill="none" stroke="#64748b" stroke-width="1.5"/></marker><marker id="{sid}-blue-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10" fill="none" stroke="#2563eb" stroke-width="1.5"/></marker></defs>',
            '<rect width="1152" height="456" fill="#fff" aria-hidden="true"/>']
    def add(self,s): self.parts.append(s)
    def text(self,x,y,label,cls="",anchor="middle",extra=""):
        self.add(f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" dominant-baseline="central" class="ref-text {cls}" {extra}>{html.escape(label)}</text>')
    def group(self,step,cls="",fragment=True,extra=""):
        frag=f' fragment" data-fragment-index="{step-1}' if fragment and step>0 else ''
        self.add(f'<g class="reference-stage {cls}{frag}" data-step="{step}" {extra}>')
    def end(self): self.add("</g>")
    def rect(self,x,y,w,h,cls="ref-frame",rx=9,extra=""):
        self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" class="{cls}" {extra}/>')
    def node(self,x,y,w,h,label,step,kind="",textcls="",lines=None,extra=""):
        self.add(f'<g class="diagram-unit" data-step="{step}" {extra}>')
        self.rect(x,y,w,h,"diagram-shape ref-node "+kind)
        if lines:
            gap=27 if len(lines)==2 else 24
            for i,(line,cls) in enumerate(lines):
                self.text(x+w/2,y+h/2+(i-(len(lines)-1)/2)*gap,line,cls)
        else:self.text(x+w/2,y+h/2,label,textcls)
        self.end()
    def edge(self,d,flow=None,blue=False,arrow=True):
        name="blue-arrow" if blue else "arrow"
        attrs=f' data-flow="{flow}"' if flow else ''
        marker=f' marker-end="url(#{self.sid}-{name})"' if arrow else ''
        self.add(f'<path d="{d}" class="ref-edge diagram-edge{" blue" if blue else ""}"{attrs}{marker}/>')
    def finish(self):
        return "\n".join(self.parts+["</svg>"])

def plan(cue,para,focus,selector,kind="outline",flows=None,stagger=0,emphasis=None):
    p=dict(cue=cue,paragraphs=[para],focus=focus,idle=[dict(selector=selector,kind=kind,duration=6500,stagger=stagger,offset=0)])
    if flows:p["flows"]=flows
    if emphasis:p["emphasis"]=emphasis
    return p

def save(folder,topic,d,plans,note):
    directory=root/"slides"/folder
    svg=d.finish()
    file=directory/"slide.html"; old=file.read_text(encoding="utf-8")
    markup,count=re.subn(r'<div class="topic-body">[\s\S]*?</div>\s*<footer','<div class="topic-body"><figure class="topic-visual">\n'+svg+'\n</figure></div>\n    <footer',old,count=1)
    if not count:
        markup,count=re.subn(r'<div class="split-body">[\s\S]*?</div>\s*<footer','<div class="topic-body"><figure class="topic-visual">\n'+svg+'\n</figure></div>\n    <footer',old,count=1)
    assert count==1,folder
    markup=re.sub(r'<strong>Note:</strong>[^<]*',"<strong>Note:</strong> "+html.escape(note),markup,count=1)
    if topic==15:markup=markup.replace('data-visual-kind="chart"','data-visual-kind="chart"')
    file.write_text(markup,encoding="utf-8")
    layout=f'.reveal .slides section#topic-{topic:02},#topic-{topic:02} .slide-inner{{background:#fff}}\n#topic-{topic:02} .topic-body{{display:block;height:456px}}\n#topic-{topic:02} .topic-visual{{height:456px}}\n#topic-{topic:02} .motion-packet{{fill:#2563eb}}\n'
    (directory/"styles.css").write_text("/* Layout adapted from the supplied diagram references. */\n"+layout+d.css,encoding="utf-8")
    (directory/"animation.json").write_text(json.dumps(plans,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    static=svg.replace('<rect width="1152"',"<style>"+d.css+"</style>\n<rect width=\"1152\"",1)
    (directory/"assets/diagram-on-slide.svg").write_text(static,encoding="utf-8")

# Reference 5 -> page 4: vertical execution path, source-faithful warm/cold states.
d=Diagram("execution-reference","Serverless execution model, adapted from review Figure 2","An HTTP request passes through an API Gateway and controller. The controller routes to existing or newly initialized environments. Functions use cloud vendor services and an external database. Colors retain warm/cold distinctions from the source; the drawing is schematic.")
d.group(0)
d.node(376,2,400,44,"Client / HTTP Request",0)
d.edge("M576 46V70","ingress")
d.node(376,70,400,44,"API Gateway",0)
d.edge("M576 114V138","gateway-controller")
d.node(376,138,400,44,"Controller",0)
d.end()
d.group(1)
for x,label,state,kind in [(64,"Function 1","Warm start","warm"),(428,"Function 2","Cold start","cold"),(792,"Function 3","Cold start","cold")]:
    cx=x+148
    d.edge(f"M576 182V206H{cx}V232",f"dispatch-{label[-1]}")
    d.node(x,232,296,64,"",1,kind,lines=[(label,""),(state,kind+" ref-small")])
d.end()
d.group(2)
for cx in [212,576,940]:d.edge(f"M{cx} 296V318H576V334",f"backend-{cx}")
d.node(290,334,572,44,"Cloud Vendor Services",2,"handler")
d.end()
d.group(3)
d.edge("M576 378V402","external-db")
d.node(366,402,420,44,"External Database",3)
d.end()
save(folders[0],3,d,[
 plan("Theo nhánh HTTP request qua API Gateway đến controller.",1,'.diagram-unit[data-step="0"]','.diagram-unit[data-step="0"]>.diagram-shape',flows=[["ingress"],["gateway-controller"]]),
 plan("Phân biệt environment warm và environment phải initialization.",2,'.diagram-unit[data-step="1"]','.diagram-unit[data-step="1"]>.diagram-shape',flows=[["dispatch-1","dispatch-2","dispatch-3"]]),
 plan("Theo các function đến dịch vụ của cloud vendor.",3,'.diagram-unit[data-step="2"]','.diagram-unit[data-step="2"]>.diagram-shape',flows=[["backend-212","backend-576","backend-940"]]),
 plan("Đọc external database và chốt vai trò của backend state.",4,'.diagram-unit[data-step="2"],.diagram-unit[data-step="3"]','.diagram-unit[data-step="3"]>.diagram-shape',flows=[["external-db"]])
],"Schematic HTTP path; other event sources can bypass the API Gateway.")

# Reference 1 -> page 5: same vertical boxes, dashed sandbox and directional arrows for all three models.
d=Diagram("serving-reference","Three serverless request serving architectures, adapted from EuroSys Figure 7","API long polling, HTTP server, and code/binary execution. Runtime components are blue and user code is green. Dashed frames mark sandboxes. Poll/result and event arrows are opposite directions; the queue can be inside the scaling unit on some platforms.")
d.node(356,0,440,44,"Ingress / Load Balancer",0)
d.edge("M576 44V58H188V80",arrow=True)
d.add('<path class="ref-rule" d="M384 76V454M768 76V454"/>')
for model,cx in enumerate([188,576,964]):
    d.group(model,"diagram-model",fragment=model>0,extra=f'data-model="{model}"')
    if model:d.edge(f"M576 58H{cx}V80")
    x=cx-156
    d.node(x,80,312,48,["Runtime Serving API","Queue / Proxy*","Language Runtime"][model],model)
    d.rect(cx-176,198,352,196,"ref-dashed")
    d.text(cx-160,216,"Sandbox","ref-small",anchor="start")
    if model<2:
        d.node(x,242,312,48,["Function Runtime","HTTP Server"][model],model,"compute")
        d.node(x,340,312,44,["User Code / Handler","User Code / HTTP Handler"][model],model,"handler","ref-small" if model else "")
        left,right=cx-68,cx+68
        tag="poll" if model==0 else "http"
        d.edge(f"M{left} 242V128",tag+"-result",blue=True)
        d.edge(f"M{right} 128V242",tag+"-event",blue=True)
        d.text(left-15,174,["Poll / result","Response"][model],"ref-small blue",anchor="end")
        d.text(right+15,174,["Event","Request"][model],"ref-small blue",anchor="start")
        d.edge(f"M{left} 290V340",tag+"-call")
        d.edge(f"M{right} 340V290",tag+"-return")
        d.text(left-15,316,"Call","ref-small",anchor="end")
        d.text(right+15,316,"Return","ref-small",anchor="start")
    else:
        d.node(x,270,312,100,"",2,"handler",lines=[("User Code /",""),("Compiled Binary","")])
        d.edge(f"M{cx-68} 128V270","binary-execute",blue=True)
        d.edge(f"M{cx+68} 270V128","binary-output",blue=True)
        d.text(cx-83,174,"Execute","ref-small blue",anchor="end")
        d.text(cx+83,174,"Output","ref-small blue",anchor="start")
    d.text(cx,416,["API Long Polling","HTTP Server","Code / Binary Execution"][model],"ref-title ref-small")
    d.text(cx,443,["AWS Lambda","Azure, GCP, IBM, Knative","Cloudflare Workers"][model],"ref-tiny")
    d.end()
d.group(3,"comparison-cue")
for cx in [188,576,964]:d.add(f'<path d="M{cx-150} 455H{cx+150}" fill="none" stroke="#2563eb" stroke-width="2"/>')
d.end()
plans=[]
for i,(cue,flows) in enumerate([
 ("Theo vòng polling: lấy event, gọi handler và gửi kết quả.",[["poll-event"],["poll-call"],["poll-return"],["poll-result"]]),
 ("Theo request và response qua HTTP server.",[["http-event"],["http-call"],["http-return"],["http-result"]]),
 ("Theo đường execute và output của language runtime.",[["binary-execute"],["binary-output"]]),
 ("So sánh công việc runtime trong cả ba architecture.",[["poll-event","http-event","binary-execute"],["poll-call","http-call"],["poll-return","http-return","binary-output"],["poll-result","http-result"]])]):
    target=f'.diagram-model[data-model="{i}"]' if i<3 else '.diagram-model'
    plans.append(plan(cue,i+1,target,target+' .diagram-shape',flows=flows))
save(folders[1],4,d,plans,"Dashed = sandbox; queue placement varies. Provider examples follow the study.")

# Reference 4 -> page 7: requests above independent vs shared sandboxes.
d=Diagram("concurrency-reference","Single-concurrency and multi-concurrency","A sandbox is an isolated environment containing the runtime and user code. Three independent sandboxes each serve one request on the left. Three requests enter one shared sandbox on the right. CPU and memory in the shared sandbox are shared; this is a qualitative schematic.")
d.text(0,13,"Sandbox: môi trường cô lập chứa runtime và user code","ref-small",anchor="start")
for x,title in [(1,"Single-concurrency"),(591,"Multi-concurrency")]:
    d.rect(x,40,559,415,"ref-frame")
    d.text(x+18,66,title,"ref-title",anchor="start")
d.group(0,"single-model")
for i,x in enumerate([24,204,384]):
    d.node(x,100,134,50,f"Req {i+1}",0)
    d.edge(f"M{x+67} 150V190",f"single-{i}")
    d.node(x,190,134,170,"",0,"compute")
    d.text(x+67,218,"Sandbox","ref-small")
    d.rect(x+18,250,98,86,"ref-node fn-blue")
    d.text(x+67,293,"Fn")
d.text(280,388,"1 request / sandbox")
d.end()
d.group(1,"multi-model")
for i,x in enumerate([614,794,974]):
    d.node(x,100,134,50,f"Req {i+1}",1)
    d.edge(f"M{x+67} 150V190",f"multi-{i}")
d.node(614,190,494,170,"",1,"shared")
d.text(861,218,"Shared Sandbox")
d.text(861,388,"Shared CPU / Memory")
d.end()
d.group(2,"shared-functions")
for x in [636,798,960]:
    d.node(x,250,134,86,"Fn",2,"fn-amber")
d.end()
d.group(3,"provider-examples")
d.text(280,429,"AWS Lambda, Cloudflare Workers","ref-small")
d.text(861,429,"GCP, IBM","ref-small")
d.end()
save(folders[2],6,d,[
 plan("Đọc một request trong mỗi sandbox độc lập.",1,'.single-model','.single-model .diagram-shape',kind="request",flows=[["single-0","single-1","single-2"]]),
 plan("Đưa nhiều request vào cùng một sandbox.",2,'.multi-model','.multi-model .diagram-shape',flows=[["multi-0","multi-1","multi-2"]]),
 plan("Giải thích việc dùng chung CPU/memory và liên hệ thử nghiệm PyAES.",3,'.shared-functions','.shared-functions .diagram-shape',kind="request",stagger=1700),
 plan("Chốt dual penalty; ví dụ provider theo phân loại của nghiên cứu.",4,'.single-model,.multi-model,.shared-functions','.shared-functions .diagram-shape',kind="request",flows=[["single-0","single-1","single-2","multi-0","multi-1","multi-2"]],stagger=1700)
],"Qualitative schematic; provider classification follows the paper. PyAES ratios are separate experiments.")

# Reference 3 -> page 9: top/bottom comparison, 3 applications and mixed function placement.
d=Diagram("deployment-reference","Traditional cloud and serverless deployment, adapted from review Figure 6","Three applications use separately provisioned servers in the traditional model. In the serverless model, colored functions from the three applications are distributed across provider-managed servers. Placement is illustrative, not a fixed affinity or colocation guarantee.")
d.rect(1,1,1150,454,"ref-frame",rx=10)
d.text(576,19,"Traditional Cloud Computing","ref-title")
d.add('<path class="ref-rule" d="M18 198H1134"/>')
d.text(576,220,"Serverless Computing","ref-title")
d.group(0,"traditional-model")
d.node(18,88,140,44,"Client",0)
for i,y in enumerate([42,94,146]):
    d.edge(f"M158 110H230V{y+20}H320",f"traditional-{i}")
    d.node(320,y,300,40,f"Application {i+1}",0,"compute")
    d.edge(f"M620 {y+20}H810",f"app-host-{i}")
    d.node(810,y,300,40,f"Server {i+1}",0)
d.end()
d.group(1,"serverless-client")
d.node(18,328,140,44,"Client",1)
d.end()
d.group(2,"function-placement")
assignments=[[(1,1),(2,2),(3,3),(1,4)],[(2,1),(3,2),(1,3),(2,4)],[(3,1),(1,2),(2,3),(3,4)]]
for i,y in enumerate([242,307,372]):
    d.edge(f"M158 350H246V{y+30}H300",f"placement-{i}")
    d.rect(300,y,826,60,"ref-frame")
    d.text(318,y+13,f"Server {i+1}","ref-tiny",anchor="start")
    for j,(app,fn) in enumerate(assignments[i]):
        d.node(318+j*198,y+28,180,27,f"A{app}:F{fn}",2,f"app-{app}","ref-small")
for x,app in [(30,1),(136,2),(242,3)]:
    d.add(f'<circle cx="{x}" cy="444" r="4.5" fill="{["#2563eb","#059669","#d97706"][app-1]}"/>')
    d.text(x+12,444,f"App {app}","ref-tiny",anchor="start")
d.end()
d.group(3,"placement-scope")
d.text(1126,444,"Placement minh họa; provider quyết định nơi chạy","ref-tiny",anchor="end")
d.end()
save(folders[3],8,d,[
 plan("Đọc application gắn với server được cấp phát.",1,'.traditional-model','.traditional-model .diagram-shape',flows=[["traditional-0","traditional-1","traditional-2"],["app-host-0","app-host-1","app-host-2"]]),
 plan("Chuyển sang function như đơn vị triển khai.",2,'.serverless-client','.serverless-client .diagram-shape'),
 plan("Theo các function từ ba application được bố trí trên server.",3,'.function-placement','.function-placement .diagram-shape',flows=[["placement-0","placement-1","placement-2"]]),
 plan("Chốt trách nhiệm của provider và phạm vi minh họa placement.",4,'.function-placement','.function-placement .diagram-shape',flows=[["placement-0","placement-1","placement-2"]],stagger=180)
],"Illustrative function placement; no fixed host affinity or universal cost ranking.")

# Reference 2 -> page 16: raw resource inflation bars + utilization statements.
d=Diagram("billing-reference","Mean billable-resource inflation from 558.74 million Huawei trace requests","Normalized to actual usage equal to one. CPU-time means: actual 1.00, Cloudflare 1.01, AWS 2.49, GCP 3.63. Memory-time means: actual 1.00, Azure 1.57, AWS 2.72, GCP 4.35. Over 65 percent of requests use less than half their allotted CPU and approximately 76 percent use less than half their allotted memory. These are modeled resource-time ratios, not measured invoices.")
d.css+="""
@ .bar-label{font-size:19px}
@ .bar-value{font-size:19px;font-weight:600}
@ .bar-track{fill:#eef2f7}
@ .bar-cpu{fill:#347fc0}
@ .bar-memory{fill:#d47a00}
@ .bar-actual{fill:#64748b}
@ .row-outline{fill:none;stroke:#2563eb;stroke-width:1.5;stroke-opacity:0}
@ .memory-row .row-outline{stroke:#b26700}
@ .actual-row .row-outline{stroke:#64748b}
@ .stat-number{font-size:31px;font-weight:600}
@ .stat-description{font-size:17px}
""".replace("@","#billing-reference")
d.text(0,13,"558,74 triệu request hợp lệ · Huawei trace · Actual usage = 1,00×","ref-small",anchor="start")
d.text(0,46,"Billable CPU-time / Actual CPU-time","ref-title ref-small",anchor="start")
d.add('<path class="ref-rule" d="M0 181H1152"/>')
d.text(0,201,"Billable memory-time / Actual memory-time","ref-title ref-small",anchor="start")
data={"source":"[A] Section 2.3, Figure 2–3; PDF pages 4–5","trace_valid_requests":558740000,"normalization":1,"cpu":[["Actual usage",1.0],["Cloudflare",1.01],["AWS Lambda",2.49],["GCP",3.63]],"memory":[["Actual usage",1.0],["Azure",1.57],["AWS Lambda",2.72],["GCP",4.35]],"utilization":{"cpu":{"request_share_lower_bound":0.65,"allocation_fraction_upper_bound":0.5},"memory":{"request_share_approx":0.76,"allocation_fraction_upper_bound":0.5}}}
def bar(metric,provider,value,y,step):
    cls="actual-row" if value==1 else metric+"-row"
    d.add(f'<g class="resource-row chart-series {cls}" data-step="{step}" data-resource="{metric}" data-provider="{provider}" data-value="{value}">')
    d.rect(2,y-13,1148,26,"row-outline",rx=6)
    d.text(0,y,provider,"bar-label",anchor="start")
    d.rect(208,y-8,850,16,"bar-track",rx=5)
    d.rect(208,y-8,850*value/4.35,16,"bar-actual" if value==1 else "bar-"+metric,rx=5,extra=f'data-bar-value="{value}"')
    d.text(1144,y,f"{value:.2f}".replace(".",",")+"×","bar-value",anchor="end")
    d.end()
for metric,ys in [("cpu",[74,102,130,158]),("memory",[229,257,285,313])]:
    bar(metric,*data[metric][0],ys[0],0)
d.group(1,"cpu-models")
for y,(provider,v) in zip([102,130,158],data["cpu"][1:]):bar("cpu",provider,v,y,1)
d.end()
d.group(2,"memory-models")
for y,(provider,v) in zip([257,285,313],data["memory"][1:]):bar("memory",provider,v,y,2)
d.end()
d.group(3,"utilization")
for x,label,number,desc in [(1,"CPU utilization","Trên 65%","request dùng < 50% CPU được cấp"),(591,"Memory utilization","Khoảng 76%","request dùng < 50% memory được cấp")]:
    d.add('<g class="utilization-stat">')
    d.rect(x,345,559,87,"ref-frame stat-frame")
    d.text(x+17,361,label,"ref-small",anchor="start")
    d.text(x+17,401,number,"stat-number",anchor="start")
    d.text(x+214,401,desc,"stat-description",anchor="start")
    d.end()
d.end()
d.text(0,449,"Mean resource-time theo billing model; chưa phải tỷ lệ tổng hóa đơn USD.","ref-tiny",anchor="start")
save(folders[4],15,d,[
 plan("Đọc trace Huawei và baseline actual usage bằng 1.",1,'.actual-row','.actual-row .row-outline',kind="frame"),
 plan("So sánh mean billable CPU-time với actual CPU-time.",2,'.cpu-models','.cpu-models .row-outline',kind="frame",stagger=180),
 plan("So sánh mean billable memory-time với actual memory-time.",3,'.memory-models','.memory-models .row-outline',kind="frame",stagger=180),
 plan("Đọc tỷ lệ request dùng dưới nửa allocation và giữ phạm vi resource-time.",4,'.utilization','.utilization .stat-frame',kind="frame",stagger=180)
],"Huawei trace + modeled billing; ratios are mean resource-time, not measured invoices.")
data_dir=root/"slides"/folders[4]/"data"
data_dir.mkdir(exist_ok=True)
(data_dir/"billing-inflation.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
qa=root/"qa/verify-animations.cjs"
text=qa.read_text(encoding="utf-8")
text=text.replace("if(i>0&&result.points!==(i===1?0:2))","if(i>0&&result.points!==([1,3,4,6,8,15].includes(i)?0:2))")
qa.write_text(text,encoding="utf-8")
print(json.dumps({"changed_folders":folders,"backup":str(backup)}))
