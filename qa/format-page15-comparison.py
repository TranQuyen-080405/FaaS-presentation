from pathlib import Path
import json,re,zipfile,html
root=Path(r"D:\QUYEN_LAPTOP\my_desk\HCMUT STUDY K261\Cloud Computing\Seminar\serverless-presentation")
directory=root/"slides/12-distributed-benchmark"
backup=root/"qa/backups/before-page15-comparison.zip"
assert not backup.exists(),"Backup already exists; inspect before repeating."
with zipfile.ZipFile(backup,"w",zipfile.ZIP_DEFLATED) as z:
    for f in directory.rglob("*"):
        if f.is_file():z.write(f,f.relative_to(root).as_posix())
    for name in ["index.html","script.md","serverless-computing.pdf","storyboard.md","qa/verify-animations.cjs"]:
        z.write(root/name,name)
sid="communication-comparison"
svg=[f'<svg id="{sid}" xmlns="http://www.w3.org/2000/svg" width="1152" height="456" viewBox="0 0 1152 456" role="img" aria-labelledby="{sid}-title {sid}-desc">',
f'<title id="{sid}-title">1 KB communication benchmark from CIDR 2019: paired Lambda and EC2 comparisons</title>',
f'<desc id="{sid}-desc">Write plus read via S3: Lambda 108 ms, EC2 106 ms. Via DynamoDB: both 11 ms. Separate reference measurements: Lambda invocation 303 ms; EC2 ZeroMQ round trip 0.29 ms. The reference measurements use different primitives and do not define a general platform speedup.</desc>',
'<rect width="1152" height="456" fill="#fff" aria-hidden="true"/>']
def add(s):svg.append(s)
def text(x,y,label,cls="",anchor="start"):
    add(f'<text x="{x:g}" y="{y:g}" dominant-baseline="central" text-anchor="{anchor}" class="benchmark-text {cls}">{html.escape(label)}</text>')
text(0,14,"1 KB · CIDR 2019","context")
text(0,60,"Write + read","comparison-title")
for x,label,color in [(220,"Lambda","#2563eb"),(402,"EC2","#0f766e")]:
    add(f'<rect x="{x}" y="52" width="22" height="16" rx="3" fill="{color}"/>')
    text(x+34,60,label,"legend")
for value in [0,60,120]:
    x=176+560*value/120
    add(f'<path d="M{x:g} 98V342" class="benchmark-grid"/>')
    text(x,363,str(value),"axis","middle")
text(775,363,"ms","axis","end")
add('<path d="M820 44V438" class="benchmark-divider"/>')
text(862,60,"Phép đo khác","reference-heading")
records=[]
for step,service,ys in [(0,"S3",[130,170]),(1,"DynamoDB",[270,310])]:
    frag=f' fragment" data-fragment-index="{step-1}' if step else ''
    add(f'<g class="paired-service figure-panel{frag}" data-step="{step}" data-service="{service}">')
    add(f'<rect x="0" y="{ys[0]-30}" width="800" height="100" rx="8" class="reading-frame {service.lower()}-outline"/>')
    text(0,sum(ys)/2,service,"service-name")
    values=[108,106] if service=="S3" else [11,11]
    for platform,value,y,color in zip(["Lambda","EC2"],values,ys,["#2563eb","#0f766e"]):
        width=560*value/120
        add(f'<g class="benchmark-series" data-platform="{platform}" data-value-ms="{value}" data-primitive="write+read">')
        add(f'<rect x="176" y="{y-12}" width="{width:.6f}" height="24" rx="4" fill="{color}" class="latency-bar"/>')
        text(176+width+14,y,f"{value} ms","value "+platform.lower())
        add('</g>')
        records.append(dict(service=service,platform=platform,latency_ms=value,primitive="write+read"))
    add('</g>')
add('<g class="reference-measurements fragment" data-step="2" data-fragment-index="1">')
add('<g class="figure-panel invocation-reference" data-value-ms="303" data-primitive="invocation">')
add('<rect x="850" y="94" width="300" height="104" rx="8" class="reading-frame reference-outline"/>')
text(862,116,"Lambda invocation","reference-label")
text(862,164,"303 ms","reference-value lambda")
add('</g>')
add('<g class="figure-panel zeromq-reference" data-value-ms="0.29" data-primitive="round-trip">')
add('<rect x="850" y="228" width="300" height="138" rx="8" class="reading-frame reference-outline"/>')
text(862,250,"EC2 + ZeroMQ","reference-label")
text(862,280,"Round trip","reference-method")
text(862,326,"0,29 ms","reference-value ec2")
add('</g></g>')
add('<g class="benchmark-conclusion fragment" data-step="3" data-fragment-index="2">')
text(0,417,"Cùng storage → độ trễ gần nhau","conclusion")
add('</g></svg>')
svg="\n".join(svg)
file=directory/"slide.html";markup=file.read_text(encoding="utf-8")
markup,n=re.subn(r'<div class="topic-body">[\s\S]*?</div>\s*<footer','<div class="topic-body"><figure class="topic-visual">\n'+svg+'\n</figure></div>\n    <footer',markup,count=1)
assert n==1
markup=markup.replace('data-visual-kind="table"','data-visual-kind="chart"')
markup=re.sub(r'<strong>Note:</strong>[^<]*',"<strong>Note:</strong> Historical 1 KB benchmark; invocation, write+read and round trip are distinct measurements.",markup,count=1)
file.write_text(markup,encoding="utf-8")
visual_css=f'''
#{sid} .benchmark-text{{fill:#111827;font:400 22px "Segoe UI",Arial,sans-serif}}
#{sid} .context{{font-size:20px;fill:#475569}}
#{sid} .comparison-title{{font-size:23px;font-weight:600}}
#{sid} .legend{{font-size:21px}}
#{sid} .service-name{{font-size:25px;font-weight:600}}
#{sid} .value{{font-size:27px;font-weight:600}}
#{sid} .lambda{{fill:#1d4ed8}}
#{sid} .ec2{{fill:#0f766e}}
#{sid} .axis{{font-size:17px;fill:#64748b}}
#{sid} .benchmark-grid{{fill:none;stroke:#e2e8f0;stroke-width:1}}
#{sid} .benchmark-divider{{fill:none;stroke:#cbd5e1;stroke-width:1.5}}
#{sid} .reference-heading{{font-size:19px;font-weight:600;fill:#475569}}
#{sid} .reference-label{{font-size:20px}}
#{sid} .reference-method{{font-size:18px;fill:#64748b}}
#{sid} .reference-value{{font-size:34px;font-weight:600}}
#{sid} .conclusion{{font-size:25px;font-weight:600;fill:#1d4ed8}}
#{sid} .reading-frame{{fill:none;stroke:#2563eb;stroke-width:1.5;stroke-opacity:0}}
#{sid} .reference-outline{{stroke:#94a3b8}}
'''
layout_css='''/* Pair like-for-like storage measurements; retain distinct primitives as references. */
.reveal .slides section#topic-12,#topic-12 .slide-inner{background:#fff}
#topic-12 .topic-body{display:block;height:456px}
#topic-12 .topic-visual{height:456px}
'''
(directory/"styles.css").write_text(layout_css+visual_css,encoding="utf-8")
static=svg.replace('<rect width="1152"',"<style>"+visual_css+"</style>\n<rect width=\"1152\"",1)
(directory/"assets/communication-comparison.svg").write_text(static,encoding="utf-8")
plans=[
 dict(cue="So hai thanh Lambda và EC2 khi cùng write + read qua S3.",paragraphs=[1],focus='.paired-service[data-service="S3"]',idle=[dict(selector=".s3-outline",kind="frame",duration=6500,stagger=0,offset=0)]),
 dict(cue="So tiếp hai kết quả bằng nhau khi cùng dùng DynamoDB.",paragraphs=[2],focus='.paired-service[data-service="DynamoDB"]',idle=[dict(selector=".dynamodb-outline",kind="frame",duration=6500,stagger=0,offset=0)]),
 dict(cue="Đọc hai mốc tham chiếu với primitive invocation và round trip.",paragraphs=[3],focus=".reference-measurements",idle=[dict(selector=".reference-outline",kind="frame",duration=6500,stagger=180,offset=0)]),
 dict(cue="Chốt kết quả cùng storage và hệ quả đối với communication.",paragraphs=[4],focus=".paired-service",emphasis=".benchmark-conclusion",idle=[dict(selector=".s3-outline,.dynamodb-outline",kind="frame",duration=6500,stagger=180,offset=0)])
]
(directory/"animation.json").write_text(json.dumps(plans,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
speech=[
"Hình giữ benchmark truyền một KB dữ liệu trong nghiên cứu năm 2019. Phần so sánh chính đặt Lambda và EC2 cạnh nhau khi cùng thực hiện write rồi read qua một storage service. Với S3, thanh xanh dương của Lambda là 108 ms, còn thanh xanh lá của EC2 là 106 ms. Hai kết quả gần nhau dù môi trường thực thi khác nhau.",
"Với DynamoDB, cả Lambda và EC2 đều có latency khoảng 11 ms, nên hai thanh dài bằng nhau. Trong các phép đo này, đổi từ Lambda sang EC2 nhưng vẫn giữ cùng storage service không làm latency giảm đáng kể. Đây là cơ sở để tác giả xác định overhead của intermediary storage trong cách tổ chức communication đang xét.",
"Hai mốc bên phải đo những primitive khác. Lambda invocation là một no-op function nhận đối số một KB, có latency trung bình 303 ms. EC2 với ZeroMQ đo một network round trip giữa hai instance, có kết quả 290 microsecond, tương đương 0,29 ms. Ta giữ chúng như các mốc tham chiếu, không lấy tỷ lệ 303 chia cho 0,29 làm speedup chung giữa Lambda và EC2.",
"Điểm cần rút ra là lựa chọn communication medium có thể quyết định phần lớn độ trễ của distributed application. Trong case study leader election qua DynamoDB, tác giả đo một vòng mất 16,7 giây và ước tính ít nhất 450 USD mỗi giờ cho cluster 1.000 node theo polling pattern của nghiên cứu. Các kết quả này thuộc điều kiện năm 2019 và giúp giải thích hệ quả kiến trúc, không thay thế phép đo cho workload hiện tại."
]
words=["1 KB · CIDR 2019; write + read.","S3: Lambda 108 ms; EC2 106 ms.","DynamoDB: Lambda 11 ms; EC2 11 ms.","Mốc tham chiếu khác primitive: Lambda invocation 303 ms; EC2 + ZeroMQ round trip 0,29 ms.","Cùng storage → độ trễ gần nhau."]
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
motion="Các cặp thanh hiện lần lượt theo storage service, rồi đến hai mốc tham chiếu bên phải và dòng kết luận. Khi dừng, khung đọc được nhấn nhẹ quanh nhóm đang giải thích. Giá trị, độ dài thanh và thang 0–120 ms giữ nguyên; không chạy đếm số hoặc tạo thêm mẫu đo."
script=replace_section(script,"### Chuyển động khi giữ slide",motion)
(directory/"script.md").write_text(script,encoding="utf-8")
content=content.rstrip()+"\n\n## Diagram so sánh trên slide\n\n- [Biểu đồ cặp Lambda và EC2](assets/communication-comparison.svg)\n"
(directory/"content.md").write_text(content,encoding="utf-8")
data=dict(source="[C] Section 3.1, Table 1, PDF page 5",payload_kb=1,year=2019,axis_max_ms=120,paired_storage=records,references=[dict(platform="Lambda",primitive="invocation",latency_ms=303),dict(platform="EC2",library="ZeroMQ",primitive="round-trip",latency_ms=0.29)])
(directory/"data").mkdir(exist_ok=True)
(directory/"data/communication-comparison.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
# Retain source-aware verification for this page after removing the two prose bullets.
f=root/"qa/verify-animations.cjs";t=f.read_text(encoding="utf-8")
assert "'12-distributed-benchmark'" not in t.split("const expected")[0]
t=t.replace("const diagramOnly=new Set([","const diagramOnly=new Set(['12-distributed-benchmark',",1)
f.write_text(t,encoding="utf-8")
# Keep the storyboard entry synchronized with the reordered explanation.
f=root/"storyboard.md";t=f.read_text(encoding="utf-8")
meaning=script.split("### Ý nghĩa và mạch lập luận")[1].split("\n### ")[0].strip()
source=script.split("### Nguồn và phạm vi")[1].strip()
entry="## Slide 15. Distributed Computing Benchmark\n\n"+meaning+"\n\n"+"\n".join(f'- Nhịp {i+1}, đoạn {i+1}: {p["cue"]}' for i,p in enumerate(plans))+"\n\n"+motion+"\n\nNguồn: "+source+"\n\n"
t,n=re.subn(r"^## Slide 15\.[\s\S]*?(?=^## Slide 16\.)",entry,t,count=1,flags=re.M)
assert n==1
f.write_text(t,encoding="utf-8")
print("Page 15: paired storage bars, two reference measurements, one takeaway.")
