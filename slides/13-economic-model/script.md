# Serverless Cost: Model, Price & Billing

**Mục nội dung:** 13–15. **Phần:** 2.

### Ý nghĩa và mạch lập luận

Slide gộp nối mô hình chi phí, đơn giá và billable resource-time thành một mạch lập luận. Ba nội dung tích lũy trong cùng khung hình sau ba lần bấm: công thức chiếm toàn vùng nội dung ở nhịp đầu, thu nhỏ để thêm đơn giá ở nhịp hai, rồi thu gọn cả hai để thêm billable resource-time ở nhịp ba. Đơn giá và lượng tài nguyên bị tính phí là hai yếu tố khác nhau; các hệ số resource-time không được diễn giải thành tỷ lệ tổng hóa đơn.

### Nội dung trên slide

- Nhịp 1: công thức FaaS, IaaS, PaaS và đầy đủ chú thích m, p, T(m), C(p,m), F(p), N, VM_rmax, C_VM(p), I, T, C.
- Nhịp 2: Lambda 100%, EC2 41.1%, Fargate 47.8% theo cấu hình trong [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374).
- Nhịp 3: 558,74 triệu request; CPU 1.01×/2.49×/3.63×; memory 1.57×/2.72×/4.35× và hai thống kê utilization.

### Speaker Script

Ở phần chi phí, ta cần phân biệt ba câu hỏi: mô hình lấy những đại lượng nào để tính tiền, đơn giá của tài nguyên là bao nhiêu, và lượng tài nguyên bị tính phí khác lượng thực tế dùng như thế nào. Ba lần bấm lần lượt mở ba góc nhìn này. Cần ghép chúng lại mới có cơ sở đọc tổng chi phí của một workload.

Với FaaS, bài khảo sát mô tả chi phí mỗi execution bằng duration theo cấu hình tài nguyên, nhân với đơn giá theo thời gian, rồi cộng overhead cố định trên mỗi invocation. Ở đây, m là cấu hình tài nguyên và p là nền tảng. T(m) là thời gian chạy với cấu hình m, C(p,m) là đơn giá theo đơn vị thời gian cho cấu hình đó trên nền tảng p, còn F(p) là overhead cố định mỗi invocation, chẳng hạn phí xử lý request. Tài nguyên ảnh hưởng đến cả đơn giá lẫn thời gian chạy, nên lựa chọn cấu hình có thể tác động đến nhiều thành phần cùng lúc.

Với IaaS, mô hình ước lượng số VM cần để phục vụ incoming request rate. Tác giả lấy request rate chia cho năng lực phục vụ tối đa của một VM, làm tròn lên, rồi nhân chi phí thuê VM. Trong công thức này, N là request rate, VM_rmax là năng lực phục vụ tối đa của một VM mà vẫn giữ SLO, còn C_VM(p) là giá thuê VM trên nền tảng p trong kỳ so sánh. Dấu ngoặc trần thể hiện làm tròn lên số VM cần thuê. N ở đây khác N dùng để chỉ tổng số invocation trong biểu thức tổng chi phí FaaS.

Với PaaS, I là số application instance đang hoạt động, T là thời gian hoạt động của instance, còn C là đơn giá theo instance-time. Chi phí giản lược là tích của ba đại lượng này. Khi so các công thức, request rate phải cùng đơn vị với capacity của VM, còn giá thuê VM phải ứng với cùng kỳ tính chi phí. Nếu không thống nhất những điều kiện này, các kết quả tiền tệ sẽ không có cùng ý nghĩa.

Đây là các mô hình giản lược để giải thích cost behavior. Chúng chưa bao gồm đầy đủ networking, discount, cold start, concurrency và billing rule riêng của provider. Ta sẽ dùng chúng làm khung đọc: trước hết xem đơn giá, sau đó xem lượng tài nguyên và thời gian được đưa vào hóa đơn.

Bài chi phí bắt đầu bằng so sánh Lambda, EC2 và Fargate trên phần cứng ARM tại us-east-2. Các cấu hình đều có một vCPU. Tuy nhiên, Lambda có 1.769 MB RAM và 512 MB ephemeral storage, còn EC2 và Fargate trong phép so sánh có hai GB RAM và một GB storage.

Lấy đơn giá Lambda mỗi giây làm baseline 100%, EC2 c6g.medium có giá bằng 41,1% baseline. Con số này mô tả mức giá tài nguyên theo cấu hình và kỳ tính trong paper. Nó chưa cho biết ứng dụng sẽ sử dụng tài nguyên đó trong bao lâu hoặc hiệu quả đến mức nào.

Fargate trong cùng phép so sánh có đơn giá bằng 47,8% Lambda. Paper chưa cộng invocation fee của Lambda vào so sánh này. Vì vậy, khi đọc ba thanh, ta cần giữ đúng ý nghĩa là đơn giá của các cấu hình được chọn, với các khác biệt tài nguyên đã nêu.

Để đi từ đơn giá đến tổng bill, ta còn phải biết thời gian giữ tài nguyên, mức sử dụng, số invocation và các khoản liên quan. Chênh lệch trong hình đặt ra vấn đề cho phần tiếp theo: ngay cả khi đơn giá đã biết, billing model còn quyết định lượng tài nguyên nào được tính phí.

Để nhìn rõ khoảng cách giữa tài nguyên được dùng và tài nguyên được tính phí, tác giả áp các billing model lên 558,74 triệu request hợp lệ từ trace Huawei. Trong hai nhóm thanh, actual usage được chuẩn hóa bằng một. Thanh của từng model cho biết mean billable resource-time lớn gấp bao nhiêu lần lượng thực tế sử dụng trên cùng tập request.

Nhóm đầu tiên xét CPU-time. Mean billable CPU-time của Cloudflare bằng 1,01 lần actual usage, AWS Lambda bằng 2,49 lần và GCP bằng 3,63 lần. Cách đọc là so lượng CPU-time được model tính phí với lượng CPU thực sự tiêu thụ. Vì đầu vào là cùng một trace, phép so sánh này giúp tách ảnh hưởng của billing model khỏi khác biệt về đơn giá.

Nhóm tiếp theo xét memory-time. Các hệ số mean được báo cáo là 1,57 lần với Azure, 2,72 lần với AWS Lambda và 4,35 lần với GCP. Đây là lượng bộ nhớ gắn với thời gian sử dụng, không chỉ là dung lượng RAM tại một thời điểm. Dưới allocation-based wall-clock billing, function có thể giữ allocation trong lúc chờ remote API hoặc khi sử dụng ít tài nguyên hơn mức đã cấp.

Figure 3 giúp giải thích khoảng cách đó: hơn 65 phần trăm request dùng dưới một nửa CPU được cấp, và khoảng 76 phần trăm request dùng dưới một nửa memory được cấp. Các tỷ lệ này cho thấy allocation và consumption có thể khác nhau đáng kể. Tuy nhiên, đây là kết quả khi áp billing model lên trace Huawei, không phải hóa đơn thực đo trên từng provider. Muốn so tổng tiền, ta vẫn phải kết hợp resource-time với đơn giá và các khoản phí khác.

### Điều khiển diagram và figure

Khi vào slide — Giới thiệu ba câu hỏi về chi phí. Đọc đoạn 1.

Bấm 1 — Hiện lớn ba công thức FaaS, IaaS và PaaS cùng đầy đủ giải thích ký hiệu. Đọc đoạn 2–5.

Bấm 2 — Thu nhỏ công thức sang trái, giữ chú thích ngắn và thêm biểu đồ đơn giá Lambda, EC2, Fargate bên cạnh. Đọc đoạn 6–9.

Bấm 3 — Gom công thức và đơn giá về hai cột trái, thêm CPU-time, memory-time và utilization bên phải. Cả ba nội dung cùng hiện. Đọc đoạn 10–13.

Bấm tiếp — Chuyển sang slide kế tiếp. Bấm lùi sẽ quay lại từng nội dung trước.

### Chuyển động khi giữ slide

Công thức chuyển từ toàn chiều rộng sang cột trái; khi thêm nội dung thứ ba, công thức và đơn giá tiếp tục thu gọn về hai cột trái. Các nội dung đã hiện vẫn nằm trong cùng khung hình. Viền phần đang đọc tiếp tục nhấn nhẹ khi dừng. Hệ số dữ liệu và tỷ lệ thanh giữ nguyên dù khung đổi kích thước. Reduced motion bỏ chuyển động. PDF giữ bố cục cuối với cả ba nội dung.

### Nguồn và phạm vi

[Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §5.4, Eq. (1)–(4), PDF tr. 10–11.

Trong công thức IaaS, N và VM_rmax phải dùng cùng đơn vị request/time. C_VM phải ứng với cùng kỳ tính chi phí. Không cộng hoặc so sánh tổng tiền giữa các công thức nếu chưa thống nhất workload và khoảng thời gian.

[Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §1, PDF tr. 1.

Biểu đồ này được dựng từ văn bản §1, không phải Figure 1 của [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374). Không trình bày đây là bảng giá hôm nay hoặc tỷ lệ tổng hóa đơn ứng dụng.

[Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2.3, Figure 2–3, PDF tr. 4–5.

Các tỷ lệ là mean inflation khi áp billing model lên cùng trace Huawei. Không diễn giải thành tỷ lệ tổng hóa đơn USD hoặc thành kết quả giống nhau cho mọi request. Trace gốc có 947,97 triệu request; tác giả loại các bản ghi không hợp lệ theo §2.3.
