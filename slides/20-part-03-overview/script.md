# Modern Serverless Optimization

**Loại slide:** Mở đầu Part 03.

### Ý nghĩa và mạch lập luận

Slide mở đầu phần III, nối các vấn đề hiệu năng và chi phí với cơ chế OS scheduling và những quyết định tối ưu. Hai nhánh provider và user hướng về cost/latency để phân biệt nơi có thể can thiệp. Sơ đồ không khẳng định mọi kỹ thuật đều cải thiện đồng thời hai mục tiêu.

### Nội dung trên slide

- PART 03 — Modern Serverless Optimization
- Scheduling and optimization for providers and users.
- Provider / Scheduling và User / Configuration → Cost / Latency.

### Speaker Script

Phần cuối đi xuống tầng OS để giải thích những hành vi mà CPU allocation danh nghĩa chưa mô tả đầy đủ. Chúng ta sẽ xem overallocation, scheduling granularity và quantization, rồi dùng các quan sát đó để hiểu những lựa chọn tối ưu.

Sơ đồ bên phải phân biệt hai phía có thể đưa ra quyết định: provider tổ chức scheduling và tài nguyên, còn user lựa chọn cấu hình cùng cách tổ chức workload. Các hướng tối ưu cần được đánh giá cùng cost, latency và khả năng dự đoán hiệu năng; sau đó, bài trình bày sẽ nối đến các hướng nghiên cứu tiếp theo.

### Điều khiển diagram và figure

Khi vào slide — Giới thiệu chủ đề và sơ đồ tổng quan, đọc đoạn 1–2. Bấm tiếp một lần để vào slide nội dung đầu tiên của part.

### Chuyển động khi giữ slide

Sơ đồ hiện cùng tiêu đề khi chuyển vào slide. Viền các thành phần được nhấn nhẹ và dấu di chuyển theo chiều mũi tên. Không có bước reveal bổ sung; chuyển động không biểu diễn số liệu hoặc thời gian đo được.

### Nguồn và phạm vi

[Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §4–5; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §9; [Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §4; [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §6.

Sơ đồ tóm tắt các quan hệ và nhóm nội dung đã được trình bày trong project; không thêm benchmark hoặc số liệu mới.
