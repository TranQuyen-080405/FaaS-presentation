from pathlib import Path
import json,re
root=Path(r"D:\QUYEN_LAPTOP\my_desk\HCMUT STUDY K261\Cloud Computing\Seminar\serverless-presentation")
configs={
"03-execution-flow":{
"meaning":"Slide theo nhánh HTTP request để làm rõ chuỗi trách nhiệm từ API Gateway và controller đến execution environment, function và backend services. Màu warm/cold phân biệt khả năng tái sử dụng môi trường với initialization. Đây là nền tảng để đi sâu vào serving architecture và cold-start latency; các trigger khác có thể có đường vào controller khác.",
"words":["Client / HTTP Request → API Gateway → Controller","Function instances: warm start hoặc cold start","Cloud Vendor Services → External Database"],
"speech":[
"Luồng trong hình minh họa một request đi qua API Gateway rồi đến controller. Controller đại diện cho phần điều phối: tiếp nhận sự kiện đã được xử lý ở phía platform và xác định function cần thực thi. Với các loại event khác, đường kích hoạt có thể khác nhánh HTTP này; ta không cần giả định mọi trigger đều đi qua API Gateway.",
"Ở hàng function, ta phân biệt environment đã sẵn sàng với environment cần được khởi tạo. Warm start có thể tái sử dụng một môi trường đang còn được giữ. Cold start cần initialization trước khi thực thi user code, nên có thêm thời gian chuẩn bị. Các ô đặt cạnh nhau thể hiện những trạng thái có thể gặp, không phải các bước bắt buộc chạy lần lượt.",
"Sau khi được điều phối, function thực thi business logic và sử dụng những dịch vụ do cloud vendor cung cấp. Các backend service như storage hoặc database là nơi ứng dụng đọc, ghi và trao đổi dữ liệu cần duy trì. Vì vậy, đường đi của request còn bao gồm những tương tác bên ngoài phần user code.",
"External database ở cuối hình làm rõ phần state nằm ngoài execution environment của function. Application không nên phụ thuộc vào giả định hai invocation kế tiếp luôn chạy cùng một môi trường và giữ nguyên local state. Developer quyết định logic và trigger, còn provider quyết định môi trường thực thi; tiếp theo, ta sẽ xem runtime nhận request và gọi user code bằng cơ chế nào."
]},
"04-request-serving-architectures":{
"words":["Ingress / Load Balancer","API Long Polling: Runtime Serving API ↔ Function Runtime ↔ User Code / Handler","HTTP Server: Queue / Proxy ↔ HTTP Server ↔ HTTP Handler","Code / Binary Execution: Language Runtime ↔ User Code / Compiled Binary"]
},
"06-concurrency-model":{
"words":["Sandbox: môi trường cô lập chứa runtime và user code","Single-concurrency: 1 request / sandbox","Multi-concurrency: nhiều request trong Shared Sandbox; Shared CPU / Memory","Ví dụ provider theo nghiên cứu: AWS Lambda, Cloudflare Workers; GCP, IBM"]
},
"08-service-model-comparison":{
"words":["Traditional Cloud Computing: ba application gắn với ba server","Serverless Computing: function của ba application được bố trí trên các server","Màu xanh dương, xanh lá và cam phân biệt App 1, App 2, App 3","Placement minh họa; provider quyết định nơi chạy"],
"replace_p3":"Hình so sánh ba application trong hai cách triển khai. Ở phía traditional cloud, mỗi application được nối với một server riêng. Ở phía serverless, các ô cùng màu thuộc cùng một application, nhưng function của application đó có thể được provider bố trí trên các server khác nhau. Các nhãn A1, A2 và A3 giúp theo dõi application; vị trí từng function trong hình là minh họa, không phải cam kết về host affinity hay colocation."
},
"15-billable-resource-inflation":{
"meaning":"Slide so sánh mean billable resource-time với actual usage trên cùng trace Huawei. Hai nhóm thanh giữ cùng baseline actual usage bằng một để đọc riêng CPU-time và memory-time. Hai khung utilization giải thích vì sao allocation có thể vượt consumption. Các kết quả này mô tả lượng tài nguyên theo billing model; muốn suy ra tổng tiền còn phải kết hợp đơn giá và các khoản phí khác.",
"words":["558,74 triệu request hợp lệ từ Huawei trace; actual usage = 1,00×","CPU-time: Cloudflare 1,01×; AWS Lambda 2,49×; GCP 3,63×","Memory-time: Azure 1,57×; AWS Lambda 2,72×; GCP 4,35×","Trên 65% request dùng < 50% CPU; khoảng 76% dùng < 50% memory được cấp","Mean resource-time theo billing model; chưa phải tỷ lệ tổng hóa đơn USD"],
"speech":[
"Để nhìn rõ khoảng cách giữa tài nguyên được dùng và tài nguyên được tính phí, tác giả áp các billing model lên 558,74 triệu request hợp lệ từ trace Huawei. Trong hai nhóm thanh, actual usage được chuẩn hóa bằng một. Thanh của từng model cho biết mean billable resource-time lớn gấp bao nhiêu lần lượng thực tế sử dụng trên cùng tập request.",
"Nhóm đầu tiên xét CPU-time. Mean billable CPU-time của Cloudflare bằng 1,01 lần actual usage, AWS Lambda bằng 2,49 lần và GCP bằng 3,63 lần. Cách đọc là so lượng CPU-time được model tính phí với lượng CPU thực sự tiêu thụ. Vì đầu vào là cùng một trace, phép so sánh này giúp tách ảnh hưởng của billing model khỏi khác biệt về đơn giá.",
"Nhóm tiếp theo xét memory-time. Các hệ số mean được báo cáo là 1,57 lần với Azure, 2,72 lần với AWS Lambda và 4,35 lần với GCP. Đây là lượng bộ nhớ gắn với thời gian sử dụng, không chỉ là dung lượng RAM tại một thời điểm. Dưới allocation-based wall-clock billing, function có thể giữ allocation trong lúc chờ remote API hoặc khi sử dụng ít tài nguyên hơn mức đã cấp.",
"Figure 3 giúp giải thích khoảng cách đó: hơn 65 phần trăm request dùng dưới một nửa CPU được cấp, và khoảng 76 phần trăm request dùng dưới một nửa memory được cấp. Các tỷ lệ này cho thấy allocation và consumption có thể khác nhau đáng kể. Tuy nhiên, đây là kết quả khi áp billing model lên trace Huawei, không phải hóa đơn thực đo trên từng provider. Muốn so tổng tiền, ta vẫn phải kết hợp resource-time với đơn giá và các khoản phí khác."
],
"scope":"Các tỷ lệ là mean inflation khi áp billing model lên cùng trace Huawei. Không diễn giải thành tỷ lệ tổng hóa đơn USD hoặc thành kết quả giống nhau cho mọi request. Trace gốc có 947,97 triệu request; tác giả loại các bản ghi không hợp lệ theo §2.3."
}}
def replace_section(text,heading,body):
    pattern=r'(^'+re.escape(heading)+r'\s*\n)[\s\S]*?(?=^#{2,3} |\Z)'
    out,n=re.subn(pattern,lambda m:m.group(1)+"\n"+body.strip()+"\n\n",text,count=1,flags=re.M)
    assert n==1,heading
    return out
for folder,c in configs.items():
    directory=root/"slides"/folder
    script=(directory/"script.md").read_text(encoding="utf-8")
    content=(directory/"content.md").read_text(encoding="utf-8")
    words="\n".join("- "+t for t in c["words"])
    script=replace_section(script,"### Nội dung trên slide",words)
    content=replace_section(content,"## Chữ trên slide",words)
    if "meaning" in c:
        script=replace_section(script,"### Ý nghĩa và mạch lập luận",c["meaning"])
        content=replace_section(content,"## Ý nghĩa",c["meaning"])
    if "speech" in c:
        speech="\n\n".join(c["speech"])
        script=replace_section(script,"### Speaker Script",speech)
        content=replace_section(content,"## Nội dung nói",speech)
    if "replace_p3" in c:
        for kind in ["script","content"]:
            text=script if kind=="script" else content
            heading="### Speaker Script" if kind=="script" else "## Nội dung nói"
            speech=text.split(heading,1)[1].split("\n##",1)[0].strip()
            paras=re.split(r"\n\s*\n",speech)
            assert len(paras)==4
            paras[2]=c["replace_p3"]
            text=replace_section(text,heading,"\n\n".join(paras))
            if kind=="script":script=text
            else:content=text
    plans=json.loads((directory/"animation.json").read_text(encoding="utf-8"))
    controls="\n\n".join(("Khi vào slide" if i==0 else f"Bấm {i}")+" — "+p["cue"]+f" Đọc đoạn {i+1}." for i,p in enumerate(plans))
    script=replace_section(script,"### Điều khiển diagram và figure",controls)
    motion="Các nhóm hình hiện theo từng nhịp đọc. Khi dừng, viền phần đang giải thích được nhấn nhẹ"
    if folder=="15-billable-resource-inflation":
        motion+=". Độ dài thanh, tỷ lệ và con số giữ nguyên; không đếm số hoặc thay đổi dữ liệu. Hai khung utilization hiện ở nhịp cuối."
    else:
        motion+="; các dấu di chuyển chỉ chạy trên những mũi tên đã hiện. Chuyển động minh họa đường xử lý và hướng sự chú ý, không biểu diễn latency, throughput hoặc trace đo được."
    script=replace_section(script,"### Chuyển động khi giữ slide",motion)
    if "scope" in c:
        source="[A] §2.3, Figure 2–3, PDF tr. 4–5.\n\n"+c["scope"]
        script=replace_section(script,"### Nguồn và phạm vi",source)
        content=replace_section(content,"## Nguồn và phạm vi",source)
    if "## Diagram dùng trên slide" not in content:
        content=content.rstrip()+"\n\n## Diagram dùng trên slide\n\n- [Diagram SVG](assets/diagram-on-slide.svg)\n"
    (directory/"script.md").write_text(script,encoding="utf-8")
    (directory/"content.md").write_text(content,encoding="utf-8")
print("Updated meaning, speech and animation cues for five matched slides.")
