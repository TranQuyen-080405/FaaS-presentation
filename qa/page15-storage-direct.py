from pathlib import Path
import re,json,zipfile,html
root=Path(r"D:\QUYEN_LAPTOP\my_desk\HCMUT STUDY K261\Cloud Computing\Seminar\serverless-presentation")
d=root/"slides/12-distributed-benchmark"
backup=root/"qa/backups/before-page15-storage-direct.zip";assert not backup.exists()
with zipfile.ZipFile(backup,"w",zipfile.ZIP_DEFLATED) as z:
 for f in d.rglob("*"):
  if f.is_file():z.write(f,f.relative_to(root).as_posix())
 for n in ["index.html","script.md","serverless-computing.pdf","storyboard.md"]:z.write(root/n,n)
sid="storage-versus-direct"
s=[f'<svg id="{sid}" xmlns="http://www.w3.org/2000/svg" width="1152" height="456" viewBox="0 0 1152 456" role="img" aria-labelledby="{sid}-title {sid}-desc">',
f'<title id="{sid}-title">Communication with intermediary S3 storage versus direct ZeroMQ messaging</title>',
f'<desc id="{sid}-desc">CIDR 2019, one KB. S3 write plus read: Lambda 108 ms and EC2 106 ms. The storage diagram shows one EC2 writer/reader and an intermediary S3 service. Direct network round trip between two EC2 instances using ZeroMQ: 0.29 ms. Table 1 reports about 365 times latency for EC2 S3 relative to ZeroMQ. This compares communication methods, not a universal platform speedup.</desc>',
'<defs>']
for k,color in [("storage","#b26700"),("direct","#0f766e")]:
 s.append(f'<marker id="{sid}-{k}-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10" fill="none" stroke="{color}" stroke-width="1.5"/></marker>')
s+=['</defs>','<rect width="1152" height="456" fill="#fff" aria-hidden="true"/>']
def add(x):s.append(x)
def text(x,y,label,cls="",anchor="start"):
 add(f'<text x="{x:g}" y="{y:g}" dominant-baseline="central" text-anchor="{anchor}" class="comparison-text {cls}">{html.escape(label)}</text>')
def node(x,y,w,h,label):
 add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" class="compute-node"/>')
 text(x+w/2,y+h/2,label,"node-label","middle")
def edge(path,name,kind):
 add(f'<path d="{path}" class="communication-edge {kind}" data-flow="{name}" marker-end="url(#{sid}-{kind}-arrow)"/>')
text(0,13,"1 KB · CIDR 2019","context")
add('<g class="s3-evidence figure-panel" data-step="0">')
add('<rect x="0" y="34" width="1150" height="54" rx="8" class="reading-frame evidence-outline"/>')
text(16,61,"Cùng S3 · write + read","evidence-label")
text(480,61,"Lambda: 108 ms","evidence-value lambda")
text(737,61,"≈","equal","middle")
text(828,61,"EC2: 106 ms","evidence-value direct")
add('</g><path d="M0 96H1152" class="separator"/>')
add('<g class="with-storage figure-panel fragment" data-step="1" data-fragment-index="0" data-value-ms="106" data-primitive="write+read">')
add('<rect x="0" y="104" width="1150" height="151" rx="8" class="reading-frame storage-outline"/>')
text(0,121,"Có storage trung gian","case-title storage")
text(1128,121,"106 ms","latency storage","end")
text(1128,151,"Write + read","method","end")
node(110,156,230,82,"EC2")
add('<path d="M800 166V228C800 244 1030 244 1030 228V166" class="storage-body"/>')
add('<ellipse cx="915" cy="166" rx="115" ry="12" class="storage-body"/>')
text(915,202,"S3","storage-node-label","middle")
edge("M340 178H800","storage-write","storage")
edge("M800 218H340","storage-read","storage")
text(570,157,"Write","arrow-label storage","middle")
text(570,241,"Read","arrow-label storage","middle")
add('</g><path d="M0 269H1152" class="separator"/>')
add('<g class="without-storage figure-panel fragment" data-step="2" data-fragment-index="1" data-value-ms="0.29" data-primitive="round-trip">')
add('<rect x="0" y="276" width="1150" height="146" rx="8" class="reading-frame direct-outline"/>')
text(0,292,"Không qua storage · ZeroMQ","case-title direct")
text(1128,292,"0,29 ms","latency direct","end")
text(1128,321,"Network round trip","method","end")
node(110,330,230,72,"EC2 A")
node(800,330,230,72,"EC2 B")
edge("M340 350H800","direct-outbound","direct")
edge("M800 382H340","direct-return","direct")
text(570,368,"1 KB","arrow-label","middle")
add('</g>')
add('<g class="comparison-takeaway fragment" data-step="3" data-fragment-index="2">')
text(0,442,"Qua S3: ~365× độ trễ","takeaway storage")
text(1136,442,"Cùng EC2, khác đường giao tiếp","takeaway","end")
add('</g></svg>')
svg="\n".join(s)
f=d/"slide.html";t=f.read_text(encoding="utf-8")
t,n=re.subn(r'<figure class="topic-visual">[\s\S]*?</figure>','<figure class="topic-visual">\n'+svg+'\n</figure>',t,count=1);assert n==1
t=re.sub(r'<strong>Note:</strong>[^<]*',"<strong>Note:</strong> S3 write+read vs ZeroMQ network round trip; ~365x reported in Table 1; historical 2019 benchmark.",t,count=1)
f.write_text(t,encoding="utf-8")
css=f'''
.reveal .slides section#topic-12,#topic-12 .slide-inner{{background:#fff}}
#topic-12 .topic-body{{display:block;height:456px}}
#topic-12 .topic-visual{{height:456px}}
#{sid} .comparison-text{{fill:#111827;font:400 22px "Segoe UI",Arial,sans-serif}}
#{sid} .context{{font-size:18px;fill:#64748b}}
#{sid} .evidence-label{{font-size:21px;font-weight:600}}
#{sid} .evidence-value{{font-size:23px;font-weight:600}}
#{sid} .equal{{font-size:27px;fill:#64748b}}
#{sid} .lambda{{fill:#1d4ed8}}
#{sid} .case-title{{font-size:23px;font-weight:600}}
#{sid} .latency{{font-size:31px;font-weight:600}}
#{sid} .method{{font-size:17px;fill:#64748b}}
#{sid} .storage{{fill:#9a5b00}}
#{sid} .direct{{fill:#0f766e}}
#{sid} .node-label{{font-size:23px}}
#{sid} .storage-node-label{{font-size:23px;fill:#9a5b00}}
#{sid} .arrow-label{{font-size:18px}}
#{sid} .takeaway{{font-size:22px;font-weight:600}}
#{sid} .compute-node{{fill:#eff6ff;stroke:#2563eb;stroke-width:1.7}}
#{sid} .storage-body{{fill:#fff8ed;stroke:#b26700;stroke-width:1.7}}
#{sid} .communication-edge{{fill:none;stroke-width:2;stroke-linejoin:round}}
#{sid} .communication-edge.storage{{stroke:#b26700}}
#{sid} .communication-edge.direct{{stroke:#0f766e}}
#{sid} .separator{{fill:none;stroke:#cbd5e1;stroke-width:1.2}}
#{sid} .reading-frame{{fill:none;stroke:#64748b;stroke-width:1.4;stroke-opacity:0}}
#{sid} .storage-outline{{stroke:#b26700}}
#{sid} .direct-outline{{stroke:#0f766e}}
#{sid} .with-storage .motion-packet{{fill:#b26700}}
#{sid} .without-storage .motion-packet{{fill:#0f766e}}
'''
(d/"styles.css").write_text(css,encoding="utf-8")
(d/"assets/communication-comparison.svg").write_text(svg.replace('<rect width="1152"',"<style>"+css+"</style><rect width=\"1152\"",1),encoding="utf-8")
plans=[
 dict(cue="Cùng S3: Lambda 108 ms và EC2 106 ms gần nhau.",paragraphs=[1],focus=".s3-evidence",idle=[dict(selector=".evidence-outline",kind="frame",duration=6500,stagger=0,offset=0)]),
 dict(cue="Có storage trung gian: EC2 ghi rồi đọc qua S3, tổng 106 ms.",paragraphs=[2],focus=".with-storage",idle=[dict(selector=".storage-outline",kind="frame",duration=6500,stagger=0,offset=0)],flows=[["storage-write"],["storage-read"]]),
 dict(cue="Không qua storage: hai EC2 trao đổi trực tiếp qua ZeroMQ, round trip 0,29 ms.",paragraphs=[3],focus=".without-storage",idle=[dict(selector=".direct-outline",kind="frame",duration=6500,stagger=0,offset=0)],flows=[["direct-outbound"],["direct-return"]]),
 dict(cue="So hai cách giao tiếp trên EC2; Table 1 báo khoảng 365 lần độ trễ.",paragraphs=[4],focus=".with-storage,.without-storage",idle=[dict(selector=".storage-outline,.direct-outline",kind="frame",duration=6500,stagger=180,offset=0)],flows=[["storage-write","direct-outbound"],["storage-read","direct-return"]])
]
(d/"animation.json").write_text(json.dumps(plans,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
speech=[
"Ta bắt đầu bằng cặp số dùng cùng S3 để tách vấn đề storage khỏi môi trường thực thi. Lambda thực hiện write rồi read một KB với latency 108 ms, còn EC2 là 106 ms. Hai kết quả gần nhau. Trong benchmark này, chuyển từ Lambda sang EC2 mà vẫn giữ đường I/O qua S3 không làm độ trễ giảm đáng kể. Kết quả phù hợp với nhận định của tác giả rằng overhead lớn nằm ở dịch vụ storage trung gian.",
"Ở đường có storage trung gian, EC2 ghi dữ liệu vào S3 rồi đọc dữ liệu từ S3 về. Hai mũi tên Write và Read minh họa đúng hai thao tác của phép đo explicit I/O, với tổng latency trung bình 106 ms. Đây là cách dùng storage để chuyển và trao đổi dữ liệu thay vì truyền message trực tiếp giữa các process.",
"Ở đường không qua storage, hai EC2 instance trao đổi trực tiếp qua mạng bằng ZeroMQ. Tác giả đo một network round trip của message một KB, với kết quả 290 microsecond, tương đương 0,29 ms. S3 không nằm trên đường này. Vì vậy, phép so sánh tập trung vào hai cách tổ chức communication trên EC2, thay vì chỉ đặt tên Lambda và EC2 cạnh nhau.",
"Table 1 báo latency của EC2 I/O qua S3 khoảng 365 lần mức ZeroMQ trực tiếp. Đây là chênh lệch giữa write+read qua storage và network round trip trong benchmark năm 2019; các phép đo dùng primitive khác nhau. Nó cho thấy lựa chọn communication medium có thể tạo overhead độ trễ rất lớn trong điều kiện nghiên cứu. Con số này không phải speedup chung của EC2 so với Lambda hoặc một tỷ lệ bảo đảm cho mọi workload."
]
meaning="Trang này tập trung vào có và không có storage trung gian. Cặp Lambda/S3 108 ms và EC2/S3 106 ms hỗ trợ lập luận về overhead ở storage; hai topology tiếp theo so EC2 write+read qua S3 với direct messaging qua ZeroMQ. Bỏ các nhánh ngoài mạch so sánh này để người nghe theo được cơ chế và độ lớn latency."
words=["1 KB · CIDR 2019.","Cùng S3: Lambda 108 ms ≈ EC2 106 ms.","Có storage: EC2 → Write → S3 → Read → EC2; 106 ms, write+read.","Không qua storage: EC2 A ↔ EC2 B qua ZeroMQ; 0,29 ms, network round trip.","Table 1: EC2 I/O qua S3 ~365× latency so với ZeroMQ."]
motion="Hai topology hiện lần lượt. Dấu chuyển động theo chiều Write/Read qua S3 hoặc hai chiều round trip trực tiếp. Con số và tỷ lệ giữ nguyên; tốc độ dấu chuyển động không biểu diễn latency thực đo."
scope="[C] §3.1, Table 1, PDF tr. 5.\n\nPayload 1 KB, benchmark năm 2019. S3 là write+read, trung bình 5.000 trials; ZeroMQ là network round trip giữa hai EC2 instance, trung bình 10.000 trials. ~365× là tỷ lệ được Table 1 báo cáo giữa hai cách giao tiếp, không phải speedup chung giữa hai nền tảng. Sơ đồ S3 dùng một EC2 ghi và đọc lại; không gán số 106 ms thành phép đo end-to-end mới giữa hai EC2."
def sec(t,h,v):
 t,n=re.subn(r"(^"+re.escape(h)+r"\s*\n)[\s\S]*?(?=^#{2,3} |\Z)",lambda m:m.group(1)+"\n"+v+"\n\n",t,count=1,flags=re.M);assert n==1;return t
for name,sp,mh,wh,sh in [("script.md","### Speaker Script","### Ý nghĩa và mạch lập luận","### Nội dung trên slide","### Nguồn và phạm vi"),("content.md","## Nội dung nói","## Ý nghĩa","## Chữ trên slide","## Nguồn và phạm vi")]:
 f=d/name;t=f.read_text(encoding="utf-8")
 for h,v in [(sp,"\n\n".join(speech)),(mh,meaning),(wh,"\n".join("- "+w for w in words)),(sh,scope)]:t=sec(t,h,v)
 if name=="script.md":
  controls="\n\n".join(("Khi vào slide" if i==0 else f"Bấm {i}")+" — "+p["cue"]+f" Đọc đoạn {i+1}." for i,p in enumerate(plans))
  t=sec(t,"### Điều khiển diagram và figure",controls);t=sec(t,"### Chuyển động khi giữ slide",motion)
 f.write_text(t,encoding="utf-8")
data=dict(source="[C] Section 3.1, Table 1, PDF page 5",year=2019,payload_kb=1,s3_write_read_ms=dict(Lambda=108,EC2=106),zeromq_round_trip_ms=0.29,table_reported_s3_relative_latency=365)
(d/"data/communication-comparison.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
f=root/"storyboard.md";t=f.read_text(encoding="utf-8")
controls="\n\n".join(("Khi vào slide" if i==0 else f"Bấm {i}")+" — "+p["cue"]+f" Đọc đoạn {i+1}." for i,p in enumerate(plans))
entry="## Slide 15. Distributed Computing Benchmark\n\n"+meaning+"\n\n"+controls+"\n\n"+motion+"\n\nNguồn: "+scope+"\n\n"
t,n=re.subn(r"^## Slide 15\.[\s\S]*?(?=^## Slide 16\.)",entry,t,count=1,flags=re.M);assert n==1;f.write_text(t,encoding="utf-8")
print("Page 15: S3-mediated write/read versus direct ZeroMQ; unrelated branches removed.")
