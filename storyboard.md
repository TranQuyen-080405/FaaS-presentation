# Storyboard và animation theo kịch bản

Bản 35 slide: 1 bìa, 1 roadmap, 3 slide mở đầu part, 28 slide nội dung và 1 slide Thank you for your listening. Slide mở đầu part hiện trọn sơ đồ trong một nhịp; đa số slide nội dung có bốn nhịp. Slide 7 có hai lần bấm; slide 15 gộp ba chủ đề với ba lần bấm và 13 đoạn lời nói.

## Slide 1. Serverless Functions: From Concept to Reality

Xác định chủ đề và mạch trình bày: hiểu abstraction, phân tích đánh đổi và chi phí, rồi xem các hướng tối ưu. Slide giới thiệu nhóm được giữ trước phần nội dung kỹ thuật.

- Nhịp 1, đoạn 1, 2, 3: Giới thiệu chủ đề, nhóm tài liệu và ba phần nội dung.



Nguồn: 

## Slide 2. Roadmap

Tóm tắt ba phần theo thứ tự: understanding → cost and architectural trade-offs → future research.

## Slide 3. Understanding Serverless Computing

Slide mở đầu phần I, đặt trọng tâm vào mô hình lập trình và cách platform thực thi function. Sơ đồ bên phải nối event, function trong sandbox và backend services để người nghe có một mạch đọc trước khi đi vào abstraction, serving architecture, concurrency và lifecycle.

- Nhịp 1, đoạn 1, 2: Giới thiệu phạm vi phần 1; bấm tiếp để vào slide nội dung.

Sơ đồ hiện cùng tiêu đề khi chuyển vào slide. Viền các thành phần được nhấn nhẹ và dấu di chuyển theo chiều mũi tên. Không có bước reveal bổ sung; chuyển động không biểu diễn số liệu hoặc thời gian đo được.

Nguồn: [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §1–2; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §3.1–3.3; [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §3.1–3.3.

Sơ đồ tóm tắt các quan hệ và nhóm nội dung đã được trình bày trong project; không thêm benchmark hoặc số liệu mới.

## Slide 4. Serverless Abstraction & FaaS

Slide mở đầu xác lập serverless như một mức abstraction của cloud programming. Người nghe cần phân biệt phần logic mà developer cung cấp với phần hạ tầng provider vận hành, đồng thời hiểu FaaS và BaaS phối hợp để tạo thành ứng dụng. Đây là nền tảng để các giới hạn và chi phí ở phần sau có chỗ quy chiếu.

- Nhịp 1, đoạn 1: Nhìn bốn lớp của sơ đồ, bắt đầu từ Applications.
- Nhịp 2, đoạn 2: Giải thích Cloud Functions (FaaS) và các backend service (BaaS).
- Nhịp 3, đoạn 3: Đọc sáu thành phần trong Base Cloud Platform.
- Nhịp 4, đoạn 4: Đọc lớp Hardware rồi chốt ý nghĩa của abstraction serverless.

Bốn khung lớp và tên lớp luôn hiện để giữ mạch đọc. Các ô xuất hiện lần lượt theo Applications, Serverless Layer, Base Cloud Platform và Hardware. Khi dừng ở mỗi nhịp, viền các ô đang giải thích được nhấn nhẹ; ở nhịp cuối, lớp Hardware và Serverless Layer cùng được nhấn. Các vị trí và quan hệ trong sơ đồ giữ cố định.

Nguồn: [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §1–2, Figure 1, PDF tr. 6–8.

Đây là cách định nghĩa của Berkeley. Không đồng nhất mọi dịch vụ gắn nhãn serverless với riêng FaaS.

## Slide 5. Serverless Platforms & Use Cases

Slide đặt các thuật ngữ vừa giới thiệu vào hai nhóm triển khai có trong bài khảo sát: managed FaaS và open-source frameworks. Danh sách use case giúp hình dung phạm vi nghiên cứu, nhưng chưa được dùng để kết luận workload nào cũng chạy hiệu quả. Sự phân biệt này chuẩn bị cho việc phân tích execution model thay vì chỉ kể tên sản phẩm.

- Nhịp 1, đoạn 1: Giới thiệu nhóm managed FaaS trong khảo sát.
- Nhịp 2, đoạn 2: Đối chiếu nhóm open-source frameworks.
- Nhịp 3, đoạn 3: Nêu các nhóm ứng dụng đã được nghiên cứu.
- Nhịp 4, đoạn 4: Kết nối use case với đặc điểm workload và execution model.

Khi giữ nhịp, viền của nhóm hoặc nhánh đang giải thích tiếp tục được nhấn nhẹ. Các vị trí và quan hệ trong sơ đồ giữ cố định; việc nhấn không biểu diễn một thay đổi định lượng.

Nguồn: [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §3.4, PDF tr. 5–7; §6.1, PDF tr. 11–12.

Không dùng Figure 8 của [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) làm thị phần nền tảng. Hình đó thống kê framework trong tập nghiên cứu được khảo sát.

## Slide 6. Serverless Execution Flow

Slide theo nhánh HTTP request để làm rõ chuỗi trách nhiệm từ API Gateway và controller đến execution environment, function và backend services. Màu warm/cold phân biệt khả năng tái sử dụng môi trường với initialization. Đây là nền tảng để đi sâu vào serving architecture và cold-start latency; các trigger khác có thể có đường vào controller khác.

Khi vào slide — Theo nhánh HTTP request qua API Gateway đến controller. Đọc đoạn 1.

Bấm 1 — Phân biệt environment warm và environment phải initialization. Đọc đoạn 2.

Bấm 2 — Đọc khung Cloud Vendor Services bao quanh ba function. Đọc đoạn 3.

Bấm 3 — Theo hai chiều đọc/ghi database và đường đọc về client. Đọc đoạn 4.

Các nhóm hình hiện theo từng nhịp đọc. Khi dừng, viền phần đang giải thích được nhấn nhẹ; các dấu di chuyển chỉ chạy trên những mũi tên đã hiện. Chuyển động minh họa đường xử lý và hướng sự chú ý, không biểu diễn latency, throughput hoặc trace đo được.

Nguồn: [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §3.1–3.2, Figure 2, PDF tr. 3–4.

Tái sử dụng environment là khả năng của platform. Application không nên dựa vào bảo đảm hai invocation sẽ dùng cùng local state.

## Slide 7. Request Serving Architectures

Slide phân biệt ba serving architecture theo đường gọi user code và đường trả kết quả. Mục tiêu là làm rõ execution duration có thể bao gồm công việc của runtime và middleware. Đây là liên kết giữa cơ chế vận hành ở phần I với các overhead sẽ ảnh hưởng đến billing ở phần II.

- Nhịp 1, đoạn 1: Theo vòng polling: lấy event, gọi handler và gửi kết quả.
- Nhịp 2, đoạn 2: Theo request và response qua HTTP server.
- Nhịp 3, đoạn 3: Theo đường execute và output của language runtime.
- Nhịp 4, đoạn 4: So sánh công việc runtime trong cả ba architecture.

Các nhóm hình hiện theo từng nhịp đọc. Khi dừng, viền phần đang giải thích được nhấn nhẹ; các dấu di chuyển chỉ chạy trên những mũi tên đã hiện. Chuyển động minh họa đường xử lý và hướng sự chú ý, không biểu diễn latency, throughput hoặc trace đo được.

Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §3.2, Figure 7, PDF tr. 7–8.

Tên provider và kết quả đo phản ánh cấu hình trong nghiên cứu. Không biến phân loại này thành mô tả bảo đảm cho mọi plan/runtime hiện hành.

## Slide 8. Isolation & Autoscaling

Slide giải thích hai điều kiện hỗ trợ serverless vận hành trên hạ tầng dùng chung: isolation giữa các môi trường và khả năng điều chỉnh số lượng môi trường theo tải. Warm pool và reuse nối autoscaling với vấn đề startup overhead. Số sandbox trong hình chỉ minh họa cơ chế.

Khi vào slide — Một pool ở giữa có A/B. Đọc đoạn 1–2.

Bấm 1 — Khung nở ra, thêm C/D và nhãn Tạo thêm. Đọc đoạn 3.

Bấm 2 — Khung thu gọn, C/D mờ đi và nhãn Thu hồi. Đọc đoạn 4.

Một khung duy nhất chuyển giữa ba trạng thái. Viền sandbox tiếp tục được nhấn nhẹ khi giữ slide. Lùi nhịp khôi phục trạng thái trước. Reduced motion chuyển trạng thái ngay; PDF giữ trạng thái tổng hợp có C/D mờ. Chuyển động không mã hóa tốc độ scaling đo được.

Nguồn: [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §2.1, PDF tr. 9; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §3.3, PDF tr. 5.

Không suy ra isolation loại bỏ hoàn toàn performance interference. Không gắn tốc độ scaling định lượng nếu chưa có phép đo tương ứng.

## Slide 9. Concurrency Model

Slide phân biệt scale số sandbox với concurrency bên trong từng sandbox. Nhờ đó, người nghe hiểu vì sao nhận nhiều request đồng thời có thể làm duration tăng, rồi làm bill tăng trong wall-clock billing. Hai hệ số benchmark phải luôn đi cùng cấu hình và hai thử nghiệm riêng của paper.

- Nhịp 1, đoạn 1: Đọc một request trong mỗi sandbox độc lập.
- Nhịp 2, đoạn 2: Đưa nhiều request vào cùng một sandbox.
- Nhịp 3, đoạn 3: Giải thích việc dùng chung CPU/memory và liên hệ thử nghiệm PyAES.
- Nhịp 4, đoạn 4: Chốt dual penalty; ví dụ provider theo phân loại của nghiên cứu.

Các nhóm hình hiện theo từng nhịp đọc. Khi dừng, viền phần đang giải thích được nhấn nhẹ; các dấu di chuyển chỉ chạy trên những mũi tên đã hiện. Chuyển động minh họa đường xử lý và hướng sự chú ý, không biểu diễn latency, throughput hoặc trace đo được.

Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §3.1, Figure 6, PDF tr. 6–7.

9,65× và 1,43× thuộc hai thử nghiệm khác nhau. Không diễn giải là mọi ứng dụng multi-concurrency đều chậm theo các tỷ lệ này.

## Slide 10. Function Lifecycle & Keep-alive

Slide đặt một invocation vào vòng đời dài hơn của execution environment. Keep-alive giải thích cơ hội warm start, đồng thời bộc lộ một phần tài nguyên và công việc provider phải duy trì. Đây là cầu nối từ cơ chế vận hành sang câu hỏi chi phí.

- Nhịp 1, đoạn 1: Bắt đầu từ initialization của environment.
- Nhịp 2, đoạn 2: Theo request execution.
- Nhịp 3, đoạn 3: Giải thích keep-alive và đường reuse.
- Nhịp 4, đoạn 4: Đặt shutdown và keep-alive vào đánh đổi tài nguyên.

Ở các nhịp theo dõi luồng, dấu di chuyển tiếp tục chạy trên đường đã hiện. Những nhịp phân tích còn lại nhấn nhẹ phần đang giải thích. Chuyển động minh họa cơ chế, không mã hóa latency, throughput hoặc số request đo được.

Nguồn: [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2.4, PDF tr. 5; §3.3, Figure 9 và Table 2, PDF tr. 8–9.

Table 2 và Figure 9 ghi snapshot 15/05/2025. Freeze/resume không có nghĩa mọi request đều được reuse hoặc local state luôn tồn tại.

## Slide 11. Cost Analysis & Architectural Trade-offs

Slide mở đầu phần II, chuyển từ cách hệ thống vận hành sang các giới hạn kiến trúc và cách hình thành chi phí. Sơ đồ đặt billable resources giữa architecture và cost, đồng thời nêu vai trò của unit prices cùng fees. Đây là bản đồ nội dung, không phải công thức tính giá hoặc kết luận xếp hạng provider.

- Nhịp 1, đoạn 1, 2: Giới thiệu phạm vi phần 2; bấm tiếp để vào slide nội dung.

Sơ đồ hiện cùng tiêu đề khi chuyển vào slide. Viền các thành phần được nhấn nhẹ và dấu di chuyển theo chiều mũi tên. Không có bước reveal bổ sung; chuyển động không biểu diễn số liệu hoặc thời gian đo được.

Nguồn: [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §3; [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2–3; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §5.1–5.4; [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §5.

Sơ đồ tóm tắt các quan hệ và nhóm nội dung đã được trình bày trong project; không thêm benchmark hoặc số liệu mới.

## Slide 12. Serverless vs. IaaS & PaaS

Slide làm rõ đơn vị triển khai và mức kiểm soát trong IaaS, PaaS và FaaS. Hình so sánh cho thấy provider có thể bố trí function độc lập với application host, nhưng không dùng điều đó để xếp hạng chi phí. Phần này tạo tiêu chí để đọc các trade-off tiếp theo.

Khi vào slide — IaaS: triển khai VM và quản lý các lớp guest OS/runtime/application. Đọc đoạn 1.

Bấm 1 — PaaS: triển khai application lên platform do provider vận hành. Đọc đoạn 2.

Bấm 2 — FaaS: triển khai từng function; provider bố trí môi trường thực thi. Đọc đoạn 3.

Bấm 3 — Đọc hai màu trách nhiệm và chốt đơn vị VM → application → function. Đọc đoạn 4.

Các nhóm hình hiện theo từng nhịp đọc. Khi dừng, viền phần đang giải thích được nhấn nhẹ; các dấu di chuyển chỉ chạy trên những mũi tên đã hiện. Chuyển động minh họa đường xử lý và hướng sự chú ý, không biểu diễn latency, throughput hoặc trace đo được.

Nguồn: [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §5.1–5.2, Figure 6, Table 2, PDF tr. 8–9.

Không chép dòng xếp hạng Cost của Table 2 thành kết luận phổ quát. [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) phân tích đơn giá và overhead trong cấu hình cụ thể.

## Slide 13. One Step Forward

Trang này chỉ giải thích bước tiến autoscaling: workload dẫn dắt cấp phát/thu hồi tài nguyên, provider quản lý execution environment và developer giảm việc quản lý VM thủ công. Những giới hạn được tập trung ở trang Some Steps Back kế tiếp.

Khi vào slide — Nhìn workload và phân biệt autoscaling với việc cấp phát thủ công. Đọc đoạn 1.

Bấm 1 — Theo workload tới autoscaler do provider vận hành. Đọc đoạn 2.

Bấm 2 — Theo provider bố trí execution environments và điều chỉnh capacity. Đọc đoạn 3.

Bấm 3 — Chốt lợi ích giảm quản lý VM; chuyển sang các giới hạn ở trang sau. Đọc đoạn 4.

Các request, autoscaler và execution environment hiện theo từng nhịp. Dấu chuyển động nối workload với provider rồi tới các instance; viền nhấn tiếp tục khi giữ slide. Hình không mã hóa tốc độ scaling, latency hoặc số instance đo được.

Nguồn: [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §1.1–1.2, PDF tr. 1–2.

One Step Forward là cách đặt trọng tâm cho lợi ích autoscaling trong phần trình bày này. Paper gốc có tên One Step Forward, Two Steps Back. Sơ đồ tự diễn giải; số request/instance và chuyển động là minh họa.

## Slide 14. Some Steps Back

Trang này gom các bước lùi vào bốn giới hạn kỹ thuật mà paper phân tích: lifetime/local state, I/O, communication và specialized hardware. Đây là phần tiếp nối duy nhất sau lợi ích autoscaling ở trang trước; mỗi giới hạn được minh họa bằng cơ chế và hệ quả.

Khi vào slide — Đọc timeline riêng ≤15 phút, rồi VM chưa được bảo đảm cho lần gọi sau. Đọc đoạn 1.

Bấm 1 — Theo network dùng chung rồi đọc hai bandwidth trên mỗi function. Đọc đoạn 2.

Bấm 2 — Theo đường ghi và đọc qua storage; đường trực tiếp bị chặn. Đọc đoạn 3.

Bấm 3 — Đọc CPU/RAM và đường GPU bị chặn; chốt phạm vi 2018/2019. Đọc đoạn 4.

Bốn cơ chế hiện lần lượt theo lời nói. Timeline và local state được dẫn đọc bằng viền nhấn; những luồng I/O, storage và CPU/RAM có dấu di chuyển. Đường direct link và đường GPU bị chặn không có dấu di chuyển. Hai thanh bandwidth giữ nguyên số và độ dài; chuyển động không mô phỏng tốc độ truyền hay thời gian thực.

Nguồn: [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §3, PDF tr. 3.

Mốc 15 phút, các hạn chế và bandwidth thuộc mô tả AWS Lambda cuối năm 2018 / bài CIDR 2019. Bandwidth 538 Mbps và 28,7 Mbps/function được [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) trích dẫn từ nghiên cứu [27]. Các topology còn lại là sơ đồ diễn giải, không phải phép đo hoặc figure gốc của paper.

## Slide 15. Distributed Computing Benchmark

Năm thanh độ trễ đặt trên hai diagram dùng cùng thang tuyến tính từ 0 ms; thanh dài hơn thể hiện thời gian lâu hơn. Hai cặp số S3 và DynamoDB cho thấy: khi dùng cùng S3 hoặc cùng DynamoDB, Lambda và EC2 có latency gần bằng nhau. Hai ô bên dưới tiếp tục làm rõ sự khác nhau giữa giao tiếp qua storage trung gian và truyền trực tiếp bằng ZeroMQ trên EC2. Cách đọc đi từ ảnh hưởng của dịch vụ storage đến độ lớn overhead của đường giao tiếp.

Khi vào slide — Đọc năm thanh cùng thang ms: S3 108/106, DynamoDB 11/11, ZeroMQ 0,29. Đọc đoạn 1.

Bấm 1 — Ô trái minh họa hai máy ghi/đọc qua S3; 106 ms là phép đo EC2 I/O write+read. Đọc đoạn 2.

Bấm 2 — Không qua storage: hai EC2 trao đổi trực tiếp qua ZeroMQ, round trip 0,29 ms. Đọc đoạn 3.

Bấm 3 — So hai cách giao tiếp trên EC2; Table 1 báo khoảng 365 lần độ trễ. Đọc đoạn 4.

Biểu đồ năm thanh ở phía trên và hai ô diagram cùng hiện ngay khi vào slide; các nhịp bấm thêm nhãn Write/Read, nhãn ZeroMQ và phần kết luận. Dấu chuyển động theo chiều Write/Read qua S3 hoặc hai chiều round trip trực tiếp. Con số, tỷ lệ và độ dài thanh giữ nguyên; tốc độ dấu chuyển động không biểu diễn latency thực đo.

Nguồn: [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §3.1, Table 1, PDF tr. 5.

Payload 1 KB, benchmark năm 2019. S3 và DynamoDB là write+read, trung bình 5.000 trials; ZeroMQ là network round trip giữa hai EC2 instance, trung bình 10.000 trials. ~365× là tỷ lệ được Table 1 báo cáo giữa hai cách giao tiếp, không phải speedup chung giữa hai nền tảng. Hai máy trong sơ đồ S3 minh họa vai trò ghi và đọc qua storage. 106 ms vẫn là phép đo EC2 I/O write+read của Table 1, không phải một phép đo end-to-end mới giữa hai máy.

## Slide 16. Serverless Cost: Model, Price & Billing

Slide gộp nối mô hình chi phí, đơn giá và billable resource-time thành một mạch lập luận. Ba nội dung tích lũy trong cùng khung hình sau ba lần bấm: công thức chiếm toàn vùng nội dung ở nhịp đầu, thu nhỏ để thêm đơn giá ở nhịp hai, rồi thu gọn cả hai để thêm billable resource-time ở nhịp ba. Đơn giá và lượng tài nguyên bị tính phí là hai yếu tố khác nhau; các hệ số resource-time không được diễn giải thành tỷ lệ tổng hóa đơn.

Khi vào slide — Giới thiệu ba câu hỏi về chi phí. Đọc đoạn 1.

Bấm 1 — Hiện lớn ba công thức FaaS, IaaS và PaaS cùng đầy đủ giải thích ký hiệu. Đọc đoạn 2–5.

Bấm 2 — Thu nhỏ công thức sang trái, giữ chú thích ngắn và thêm biểu đồ đơn giá Lambda, EC2, Fargate bên cạnh. Đọc đoạn 6–9.

Bấm 3 — Gom công thức và đơn giá về hai cột trái, thêm CPU-time, memory-time và utilization bên phải. Cả ba nội dung cùng hiện. Đọc đoạn 10–13.

Bấm tiếp — Chuyển sang slide kế tiếp. Bấm lùi sẽ quay lại từng nội dung trước.

## Slide 17. Billing Overheads: Fees, Rounding & Cold Starts

Slide gộp nối ba yếu tố làm tăng chi phí ngoài execution thuần túy: invocation fee, làm tròn duration và đưa initialization vào billing. Fee và rounding hiện trước ở khung lớn. Khi bấm một lần, khung này thu nhỏ sang trái để timeline cold start hiện bên phải; hai phần cùng được giữ trên màn hình.

Khi vào slide — Giải thích invocation fee và ví dụ rounding 37 ms thành 100 ms. Đọc đoạn 1–4.

Bấm 1 — Giữ fee/rounding ở bên trái, mở timeline cold-start billing và kết quả 42,1% bên phải. Đọc đoạn 5–8.

Bấm tiếp — Chuyển sang phần Modern Serverless Optimization. Bấm lùi quay về fee/rounding ở khung lớn.







## Slide 18. Future Directions & Open Research Problems

Slide mở đầu Part 3 được giữ theo bản trước: tiêu đề bên trái và diagram nhỏ bên phải. Sau đó mới tới chuỗi 64 trạng thái nguồn và English Notes.

## Slide 19. Future Directions & Open Research Problems

Trạng thái nguồn 1, 2. Mỗi lần bấm chuyển một trạng thái, giữ English Notes nguyên văn.

1. Limits & Trade-offs
2. What’s next?


## Slide 20. From Vision to Research

Trạng thái nguồn 3, 4, 5, 6, 7, 8. Mỗi lần bấm chuyển một trạng thái, giữ English Notes nguyên văn.

1. UC Berkeley — 2019
2. The vision
3. Abstraction
4. Two perspectives
5. The critique
6. Another question


## Slide 21. From Stateless Functions to Data Locality

Trạng thái nguồn 9, 10, 11. Mỗi lần bấm chuyển một trạng thái, giữ English Notes nguyên văn.

1. Stateless
2. Network bottleneck
3. Solution


## Slide 22. RTSFaaS: Affinity-aware Leasing

Trạng thái nguồn 12, 13, 14, 15, 16. Mỗi lần bấm chuyển một trạng thái, giữ English Notes nguyên văn.

1. RTSFaaS
2. RDMA
3. Affinity-aware leasing
4. Higher throughput
5. Towards stateful serverless


## Slide 23. Specialized FaaS Orchestration

Trạng thái nguồn 17, 18, 19, 20, 21, 22. Mỗi lần bấm chuyển một trạng thái, giữ English Notes nguyên văn.

1. FaaS built on K8s
2. Short-lived functions
3. Orchestration bottleneck
4. Dirigent
5. Sandbox startup throughput
6. Specialized runtime


## Slide 24. Serverless AI and Scale to Zero

Trạng thái nguồn 23, 24, 25, 26. Mỗi lần bấm chuyển một trạng thái, giữ English Notes nguyên văn.

1. Specialized hardware
2. Load model weights
3. Scale to zero
4. Reload model weights


## Slide 25. ServerlessLLM: Fast Model Startup

Trạng thái nguồn 27, 28, 29. Mỗi lần bấm chuyển một trạng thái, giữ English Notes nguyên văn.

1. ServerlessLLM
2. Multi-tier loading
3. Locality-aware scheduling


## Slide 26. Torpor: Share GPUs Across Models

Trạng thái nguồn 30, 31, 32, 33, 34. Mỗi lần bấm chuyển một trạng thái, giữ English Notes nguyên văn.

1. Torpor
2. Torpor: model A
3. Torpor: model B
4. GPU provisioning cost
5. Beyond simple events


## Slide 27. Rethinking Function Isolation

Trạng thái nguồn 35, 36, 37, 38, 39. Mỗi lần bấm chuyển một trạng thái, giữ English Notes nguyên văn.

1. Repeated S3 transfers
2. Combine components
3. AlloyStack
4. Shared address space
5. Workflow speedup


## Slide 28. Three Levels of Research

Trạng thái nguồn 40. Mỗi lần bấm chuyển một trạng thái, giữ English Notes nguyên văn.

1. Three research levels


## Slide 29. CIDRE: Wait or Cold Start?

Trạng thái nguồn 41, 42, 43, 44, 45, 46, 47. Mỗi lần bấm chuyển một trạng thái, giữ English Notes nguyên văn.

1. All warm containers busy
2. Create another container
3. Wait for a warm container
4. CIDRE
5. Cold start ratio
6. A wrong prediction costs time
7. Adaptive scheduling


## Slide 30. DataFlower: Trigger on Data Readiness

Trạng thái nguồn 48, 49, 50. Mỗi lần bấm chuyển một trạng thái, giữ English Notes nguyên văn.

1. Control-flow
2. Data-flow
3. DataFlower results


## Slide 31. Data Locality vs. Load Balancing

Trạng thái nguồn 51, 52, 53, 54. Mỗi lần bấm chuyển một trạng thái, giữ English Notes nguyên văn.

1. Schedule near data
2. Everyone wants the same worker
3. Load balancing becomes a problem
4. Balance three objectives


## Slide 32. Function Fusion: Selective Grouping

Trạng thái nguồn 55, 56, 57, 58, 59. Mỗi lần bấm chuyển một trạng thái, giữ English Notes nguyên văn.

1. Separate functions: scale independently
2. What if we fuse everything?
3. FUSIONIZE++
4. Cheaper, but much slower
5. Find a better grouping


## Slide 33. AdaFuse: Adapt to Workload Changes

Trạng thái nguồn 60, 61, 62. Mỗi lần bấm chuyển một trạng thái, giữ English Notes nguyên văn.

1. From FUSIONIZE++ to AdaFuse
2. Adapt grouping to workload
3. Less resource allocation


## Slide 34. From Autoscaling to Intelligent Execution

Trạng thái nguồn 63, 64. Mỗi lần bấm chuyển một trạng thái, giữ English Notes nguyên văn.

1. VM, containers and serverless coexist
2. From automatic scaling to intelligent execution

## Slide 35. Thank you for your listening

Trang cảm ơn kết thúc bài trình bày.
