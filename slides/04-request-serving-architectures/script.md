# Request Serving Architectures

**Mục nội dung:** 04. **Phần:** 1.

### Ý nghĩa và mạch lập luận

Slide phân biệt ba serving architecture theo đường gọi user code và đường trả kết quả. Mục tiêu là làm rõ execution duration có thể bao gồm công việc của runtime và middleware. Đây là liên kết giữa cơ chế vận hành ở phần I với các overhead sẽ ảnh hưởng đến billing ở phần II.

### Nội dung trên slide


- Controller
- API Long Polling: Runtime Serving API ↔ Function Runtime ↔ User Code / Handler
- HTTP Server: Queue / Proxy ↔ HTTP Server ↔ HTTP Handler
- Code / Binary Execution: Language Runtime ↔ User Code / Compiled Binary

### Speaker Script

Bài chi phí phân loại ba request serving architecture. Với API long polling, runtime trong sandbox chờ và lấy event từ Runtime API. Runtime gọi user handler, nhận kết quả rồi gửi kết quả trở lại Runtime API trước khi tiếp tục chờ event. AWS Lambda là ví dụ được tác giả dùng cho cơ chế này.

Với HTTP server, request đi qua queue hoặc proxy đến một HTTP server trong execution environment. Server sau đó gọi HTTP handler chứa logic ứng dụng, rồi response đi theo chiều ngược lại. Bài báo nêu Azure, GCP, IBM và Knative trong nhóm này; vị trí queue có thể khác nhau giữa các cách triển khai.

Với code hoặc binary execution, language runtime thực thi code hoặc precompiled binary, thu output và trả kết quả. Cloudflare Workers là ví dụ trong nghiên cứu. So với hai mô hình trước, hình này cho thấy một đường thực thi với tập thành phần runtime khác, chứ không chỉ là đổi tên nơi chạy cùng một handler.

Mỗi architecture có những lợi ích riêng, đồng thời cần thực hiện những công việc phục vụ request khác nhau. HTTP server còn phải xử lý connection, routing, parsing và serialization. Trong phép đo minimal function, overhead này có thể nhìn thấy dù user code gần như không làm gì. Vì thế, khi đọc execution duration, ta cần tính đến đường phục vụ request bên dưới code.

### Điều khiển diagram và figure


Khi vào slide — Theo vòng polling: lấy event, gọi handler và gửi kết quả. Đọc đoạn 1.

Bấm 1 — Theo request và response qua HTTP server. Đọc đoạn 2.

Bấm 2 — Theo đường execute và output của language runtime. Đọc đoạn 3.

Bấm 3 — So sánh công việc runtime trong cả ba architecture. Đọc đoạn 4.

### Chuyển động khi giữ slide


Các nhóm hình hiện theo từng nhịp đọc. Khi dừng, viền phần đang giải thích được nhấn nhẹ; các dấu di chuyển chỉ chạy trên những mũi tên đã hiện. Chuyển động minh họa đường xử lý và hướng sự chú ý, không biểu diễn latency, throughput hoặc trace đo được.

### Nguồn và phạm vi

[Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §3.2, Figure 7, PDF tr. 7–8.

Tên provider và kết quả đo phản ánh cấu hình trong nghiên cứu. Không biến phân loại này thành mô tả bảo đảm cho mọi plan/runtime hiện hành.
