# Concurrency Model

**Mục nội dung:** 06. **Phần:** 1.

### Ý nghĩa và mạch lập luận

Slide phân biệt scale số sandbox với concurrency bên trong từng sandbox. Nhờ đó, người nghe hiểu vì sao nhận nhiều request đồng thời có thể làm duration tăng, rồi làm bill tăng trong wall-clock billing. Hai hệ số benchmark phải luôn đi cùng cấu hình và hai thử nghiệm riêng của paper.

### Nội dung trên slide


- A sandbox isolates the runtime and user code
- Single-concurrency: 1 request / sandbox
- Multi-concurrency: nhiều request trong Shared Sandbox; Shared CPU / Memory
- Ví dụ provider theo nghiên cứu: AWS Lambda, Cloudflare Workers; GCP, IBM

### Speaker Script

Trước hết, cần phân biệt số sandbox với số request chạy trong mỗi sandbox. Với single-concurrency, một sandbox xử lý một request tại một thời điểm. Các request đồng thời phải được phục vụ bằng những sandbox khác nhau hoặc chờ theo cơ chế của platform.

Với multi-concurrency, nhiều request có thể cùng hoạt động trong một execution environment. Chúng chia sẻ CPU và memory được cấp cho sandbox đó. Khả năng nhận thêm request vì thế không bảo đảm mỗi request giữ nguyên thời gian xử lý, nhất là khi workload cần CPU nhiều và số instance chưa kịp tăng theo tải.

Bài chi phí thử nghiệm PyAES với một vCPU trên AWS Lambda và GCP. Với cấu hình mặc định GCP được mô tả trong paper, các burst 120 giây làm duration tăng tối đa 9,65 lần ở request rate cao. Trong một thử nghiệm riêng tại 15 RPS kéo dài, sau khi scaling ổn định, duration vẫn cao hơn 1,43 lần so với mức 1 RPS.

Tác giả gọi tình huống này là dual penalty: request chậm hơn, đồng thời duration được tính phí có thể lớn hơn. Kết quả không có nghĩa multi-concurrency luôn kém hiệu quả. Nó cho thấy concurrency limit và scaling policy phải phù hợp với workload, vì thêm khả năng nhận request và thêm năng lực xử lý thực tế là hai việc cần được xem xét cùng nhau.

### Điều khiển diagram và figure


Khi vào slide — Đọc một request trong mỗi sandbox độc lập. Đọc đoạn 1.

Bấm 1 — Đưa nhiều request vào cùng một sandbox. Đọc đoạn 2.

Bấm 2 — Giải thích việc dùng chung CPU/memory và liên hệ thử nghiệm PyAES. Đọc đoạn 3.

Bấm 3 — Chốt dual penalty; ví dụ provider theo phân loại của nghiên cứu. Đọc đoạn 4.

### Chuyển động khi giữ slide


Các nhóm hình hiện theo từng nhịp đọc. Khi dừng, viền phần đang giải thích được nhấn nhẹ; các dấu di chuyển chỉ chạy trên những mũi tên đã hiện. Chuyển động minh họa đường xử lý và hướng sự chú ý, không biểu diễn latency, throughput hoặc trace đo được.

### Nguồn và phạm vi

[Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §3.1, Figure 6, PDF tr. 6–7.

9,65× và 1,43× thuộc hai thử nghiệm khác nhau. Không diễn giải là mọi ứng dụng multi-concurrency đều chậm theo các tỷ lệ này.
