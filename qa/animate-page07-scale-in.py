from pathlib import Path
import re,json,zipfile,xml.etree.ElementTree as E
root=Path(r"D:\QUYEN_LAPTOP\my_desk\HCMUT STUDY K261\Cloud Computing\Seminar\serverless-presentation")
d=root/"slides/05-isolation-autoscaling"
backup=root/"qa/backups/before-page07-scale-in.zip"
assert not backup.exists()
with zipfile.ZipFile(backup,"w",zipfile.ZIP_DEFLATED) as z:
 for f in d.rglob("*"):
  if f.is_file():z.write(f,f.relative_to(root).as_posix())
 for name in ["index.html","script.md","serverless-computing.pdf","storyboard.md"]:z.write(root/name,name)
f=d/"slide.html";t=f.read_text(encoding="utf-8")
match=re.search(r'<svg[\s\S]*?</svg>',t);ns="http://www.w3.org/2000/svg";E.register_namespace("",ns)
svg=E.fromstring(match.group());q=lambda n:"{"+ns+"}"+n
group=next(g for g in svg.findall(q("g")) if g.get("font-family"))
title=svg.find(q("title"));title.text="Isolation and autoscaling: allocate when needed, reclaim when demand falls"
high=next(e for e in group.findall(q("text")) if e.text=="Nhu cầu tăng");high.text="Nhu cầu thay đổi"
allocate=next(e for e in group.findall(q("text")) if e.text=="Cấp phát thêm")
allocate.text="Cần → tạo thêm"
allocate.set("style",allocate.get("style").replace("font-size:22px","font-size:26px"))
allocate.set("y","295")
defs=svg.find(q("defs"))
marker=E.SubElement(defs,q("marker"),{"id":"topic-05-reclaim-arrow","viewBox":"0 0 10 10","refX":"9","refY":"5","markerWidth":"8","markerHeight":"8","orient":"auto"})
E.SubElement(marker,q("path"),{"d":"M0 0L10 5L0 10z","fill":"#b26700"})
cue=E.Element(q("g"),{"class":"scale-down-cue fragment","data-step":"3","data-fragment-index":"2"})
E.SubElement(cue,q("path"),{"d":"M895 405H620","class":"diagram-edge reclaim-arrow","fill":"none","stroke":"#b26700","stroke-width":"2.5","marker-end":"url(#topic-05-reclaim-arrow)","data-flow":"autoscale-reclaim","data-flow-kind":"control"})
for x,y,label in [("757.5","382","Giảm tải → thu hồi"),("1230","475","C, D đã thu hồi")]:
 e=E.SubElement(cue,q("text"),{"x":x,"y":y,"text-anchor":"middle","class":"reclaim-label","style":"font-size:26px;font-family:Segoe UI,Arial,sans-serif;fill:#9a5b00"})
 e.text=label
elastic=[g for g in group.findall(q("g")) if g.get("data-unit") in ("6","7")]
assert len(elastic)==2
group.insert(list(group).index(elastic[0]),cue)
for g in elastic:
 g.set("data-step","2");g.set("data-fragment-index","1");g.set("class",g.get("class")+" elastic-sandbox")
 inner=E.Element(q("g"),{"class":"elastic-instance"})
 for child in list(g):g.remove(child);inner.append(child)
 g.append(inner)
svg_text=E.tostring(svg,encoding="unicode")
t=t[:match.start()]+svg_text+t[match.end():]
t=t.replace("Autoscaling điều chỉnh số execution environment","Cần thì tạo thêm; không cần thì thu hồi")
f.write_text(t,encoding="utf-8")
css='''/* Create C/D on scale-out; retire them on the following scale-in cue. */
#topic-05 .elastic-instance{transform-box:fill-box;transform-origin:center;transition:opacity 850ms ease,transform 850ms ease}
#topic-05 .elastic-sandbox.visible .elastic-instance{animation:autoscale-create 650ms ease-out both}
#topic-05 .scale-down-cue.visible ~ .elastic-sandbox .elastic-instance{animation:autoscale-retire 850ms ease-in forwards;opacity:.4;transform:none}
@keyframes autoscale-retire{from{opacity:1;transform:none}to{opacity:.4;transform:none}}
#topic-05 .scale-down-cue .motion-packet{fill:#b26700}
@keyframes autoscale-create{from{opacity:0;transform:translateY(8px) scale(.85)}to{opacity:1;transform:none}}
@media(prefers-reduced-motion:reduce){#topic-05 .elastic-instance{animation:none!important;transition:none!important}}
@media print{#topic-05 .elastic-instance{opacity:.4!important;transform:none!important;animation:none!important;transition:none!important}}
html.print-pdf #topic-05 .elastic-instance{opacity:.4!important;transform:none!important;animation:none!important;transition:none!important}
'''
f=d/"styles.css";f.write_text(f.read_text(encoding="utf-8")+"\n"+css,encoding="utf-8")
plans=json.loads((d/"animation.json").read_text(encoding="utf-8"))
plans[2]["cue"]="Tải tăng: tạo thêm sandbox C và D."
plans[2]["focus"]='.elastic-sandbox'
plans[2]["idle"][0]["selector"]='.elastic-instance>.diagram-shape'
plans[3]=dict(cue="Tải giảm: thu hồi C và D; một phần môi trường có thể được giữ để reuse.",paragraphs=[4],focus='.diagram-unit[data-unit="4"],.diagram-unit[data-unit="5"]',emphasis=".point-1",idle=[dict(selector='.diagram-unit[data-unit="4"]>.diagram-shape,.diagram-unit[data-unit="5"]>.diagram-shape',kind="outline",duration=6500,stagger=180,offset=0)],flows=[["autoscale-reclaim"]])
(d/"animation.json").write_text(json.dumps(plans,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def section(s,h,b):
 s,n=re.subn(r"(^"+re.escape(h)+r"\s*\n)[\s\S]*?(?=^#{2,3} |\Z)",lambda m:m.group(1)+"\n"+b+"\n\n",s,count=1,flags=re.M);assert n==1;return s
p3="Khi nhu cầu tăng, autoscaling cấp phát thêm execution environment. Ở nhịp cấp phát, hai sandbox C và D xuất hiện bên cạnh A và B để minh họa phần năng lực được bổ sung. Số sandbox và thời gian chuyển động chỉ minh họa cơ chế; phản ứng scaling thực tế phụ thuộc vào platform, workload và cấu hình."
p4="Khi nhu cầu giảm, provider có thể thu hồi những môi trường không còn cần thiết. Mũi tên quay về và việc C, D mờ dần rồi biến mất làm rõ chiều scale-in; A và B vẫn được giữ trong ví dụ. Provider cũng có thể giữ một phần môi trường trong warm pool để giảm chi phí khởi tạo và hỗ trợ reuse. Vì vậy, thu hồi không có nghĩa mọi môi trường đều bị hủy ngay khi rảnh. Sau số lượng instance, ta sẽ xét tiếp số request cùng chia sẻ một sandbox."
for name,h in [("script.md","### Speaker Script"),("content.md","## Nội dung nói")]:
 f=d/name;s=f.read_text(encoding="utf-8")
 speech=s.split(h)[1].split("\n##")[0].strip();pars=re.split(r"\n\s*\n",speech);assert len(pars)==4
 pars[2:]=[p3,p4];s=section(s,h,"\n\n".join(pars))
 s=s.replace("Autoscaling điều chỉnh số execution environment","Cần thì tạo thêm; không cần thì thu hồi")
 if name=="script.md":
  controls="\n\n".join(("Khi vào slide" if i==0 else f"Bấm {i}")+" — "+p["cue"]+f" Đọc đoạn {i+1}." for i,p in enumerate(plans))
  s=section(s,"### Điều khiển diagram và figure",controls)
  s=section(s,"### Chuyển động khi giữ slide","Khi bấm đến cấp phát, C và D hiện dần. Bấm tiếp sang thu hồi: C và D co nhẹ, mờ dần rồi biến mất; A và B vẫn hiện. Mũi tên thu hồi tiếp tục được dẫn đọc khi giữ slide. Lùi nhịp sẽ khôi phục trạng thái trước. Reduced motion chuyển trạng thái ngay; bản in dùng hình mờ của C/D để tóm tắt cả hai chiều. Đây là minh họa định tính, không mô phỏng độ trễ scaling thực đo.")
 f.write_text(s,encoding="utf-8")
# Preserve an independently viewable SVG overview.
svg_text=svg_text.replace("</defs>","</defs><style>"+css+"</style>",1)
(d/"assets/diagram-on-slide.svg").write_text(svg_text,encoding="utf-8")
print("Scale-out creates C/D; scale-in retires C/D while A/B remain.")
