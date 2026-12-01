# Cost Analysis & Architectural Trade-offs

**Loại slide:** Mở đầu Part 02.

### Ý nghĩa và mạch lập luận

Slide mở đầu phần II, chuyển từ cách hệ thống vận hành sang các giới hạn kiến trúc và cách hình thành chi phí. Sơ đồ đặt billable resources giữa architecture và cost, đồng thời nêu vai trò của unit prices cùng fees. Đây là bản đồ nội dung, không phải công thức tính giá hoặc kết luận xếp hạng provider.

### Nội dung trên slide

- PART 02 — Cost Analysis & Architectural Trade-offs
- Architecture, billable resources, and trade-offs.
- Architecture → Billable resources → Cost; kết hợp unit prices và fees.

### Speaker Script

Sau khi đã hiểu đường thực thi function, phần hai xét những đánh đổi mà cách tổ chức đó tạo ra. Chúng ta đối chiếu serverless với các mô hình cloud khác, rồi xem các giới hạn về dữ liệu, state và communication trước khi đi vào chi phí.

Sơ đồ bên phải nối kiến trúc với lượng tài nguyên được tính phí, rồi đến chi phí khi kết hợp đơn giá và các khoản phí. Theo mạch này, ta sẽ phân biệt actual usage với billable resources, đọc các benchmark đúng điều kiện và tránh suy ra tổng hóa đơn chỉ từ một hệ số tài nguyên.

### Điều khiển diagram và figure

Khi vào slide — Giới thiệu chủ đề và sơ đồ tổng quan, đọc đoạn 1–2. Bấm tiếp một lần để vào slide nội dung đầu tiên của part.

### Chuyển động khi giữ slide

Sơ đồ hiện cùng tiêu đề khi chuyển vào slide. Viền các thành phần được nhấn nhẹ và dấu di chuyển theo chiều mũi tên. Không có bước reveal bổ sung; chuyển động không biểu diễn số liệu hoặc thời gian đo được.

### Nguồn và phạm vi

[Serverless Computing: One Step Forward, Two Steps Back](https://www.vldb.org/cidrdb/2019/serverless-computing-one-step-forward-two-steps-back.html) §3; [Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2–3; [Emergence of serverless computing in cloud: A state-of-the-art review of challenges and opportunities](https://www.sciencedirect.com/science/article/pii/S2666827026000277) §5.1–5.4; [Cloud Programming Simplified: A Berkeley View on Serverless Computing](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-3.html) §5.

Sơ đồ tóm tắt các quan hệ và nhóm nội dung đã được trình bày trong project; không thêm benchmark hoặc số liệu mới.
