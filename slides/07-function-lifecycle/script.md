# Function Lifecycle & Keep-alive

**Mục nội dung:** 07. **Phần:** 1.

### Ý nghĩa và mạch lập luận

Slide đặt một invocation vào vòng đời dài hơn của execution environment. Keep-alive giải thích cơ hội warm start, đồng thời bộc lộ một phần tài nguyên và công việc provider phải duy trì. Đây là cầu nối từ cơ chế vận hành sang câu hỏi chi phí.

### Nội dung trên slide

- Keep-alive enables environment reuse
- Longer keep-alive retains more resources

### Speaker Script

Một execution environment có thể phục vụ nhiều invocation trước khi bị thu hồi. Bài chi phí chia lifecycle thành initialization, request execution, keep-alive và shutdown. Initialization là phần chuẩn bị môi trường, còn execution là lúc xử lý request.

Sau execution, platform có thể giữ environment để đón request tiếp theo. Nếu environment vẫn còn và được chọn lại, request mới có thể tránh một lần initialization. Đường quay lại trên hình biểu diễn khả năng reuse này; application vẫn không nên xem reuse là một bảo đảm cho mọi lần gọi.

Cách giữ environment khác nhau giữa các provider trong nghiên cứu. AWS freeze rồi resume sandbox; GCP giảm CPU xuống khoảng 0,01 vCPU trong keep-alive; Azure Consumption duy trì CPU và memory trong phép đo. Cloudflare dùng code hoặc bytecode cache và mô tả cơ chế pre-warming từ TLS handshake.

Giữ môi trường lâu hơn có thể giảm xác suất cold start, nhưng provider vẫn phải chịu phần công việc hoặc tài nguyên để duy trì khả năng sử dụng lại. Thu hồi môi trường tiết kiệm tài nguyên hơn nhưng làm lần gọi sau có thể cần initialization. Sự cân bằng này giúp ta hiểu vì sao lợi ích đơn giản ở phía developer đi cùng những quyết định về hiệu năng và chi phí ở phía provider.

### Điều khiển diagram và figure

Khi vào slide — Bắt đầu từ initialization của environment. Đọc đoạn 1.

Bấm 1 — Theo request execution. Đọc đoạn 2.

Bấm 2 — Giải thích keep-alive và đường reuse. Đọc đoạn 3.

Bấm 3 — Đặt shutdown và keep-alive vào đánh đổi tài nguyên. Đọc đoạn 4.

### Chuyển động khi giữ slide

Ở các nhịp theo dõi luồng, dấu di chuyển tiếp tục chạy trên đường đã hiện. Những nhịp phân tích còn lại nhấn nhẹ phần đang giải thích. Chuyển động minh họa cơ chế, không mã hóa latency, throughput hoặc số request đo được.

### Nguồn và phạm vi

[Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §2.4, PDF tr. 5; §3.3, Figure 9 và Table 2, PDF tr. 8–9.

Table 2 và Figure 9 ghi snapshot 15/05/2025. Freeze/resume không có nghĩa mọi request đều được reuse hoặc local state luôn tồn tại.
