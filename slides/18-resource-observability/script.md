# Resource Management & Observability

**Mục nội dung:** 18a. **Phần:** 2.

### Ý nghĩa và mạch lập luận

Slide nối việc phân bổ tài nguyên với khả năng quan sát hành vi ứng dụng. Những mục tiêu cost, latency và utilization cần dữ liệu để đánh giá; tracing và benchmarking cung cấp một phần dữ liệu đó. Các nhánh được trình bày là research directions của bài khảo sát.

### Nội dung trên slide

- Resource management cân bằng cost, latency và utilization
- Observability giúp truy vết và so sánh đúng bối cảnh

### Speaker Script

Sau các thành phần billing, ta còn cần biết hệ thống đang phân bổ tài nguyên và xử lý request như thế nào. Một quyết định có thể giảm phần tài nguyên giữ lại nhưng làm latency tăng; một quyết định khác có thể giữ nhiều environment hơn để giảm cold start. Bài khảo sát vì thế đặt resource management vào bài toán cân bằng nhiều mục tiêu.

Ở nhánh resource management, các hướng được đề cập gồm autoscaling thích ứng và adaptive memory management. Ý tưởng chung là điều chỉnh tài nguyên theo đặc điểm workload, thay vì giả định cùng một cấu hình phù hợp với mọi function hoặc mọi giai đoạn tải.

Ở nhánh observability, request có thể đi qua nhiều function instance tạm thời. Việc theo dõi đầy đủ đường đi và tái hiện lỗi trở nên phức tạp hơn so với chỉ quan sát một process tồn tại lâu. Distributed tracing và debugging giúp liên kết những phần xử lý đó để tìm nơi phát sinh vấn đề.

Benchmark cũng cần ghi rõ workload, runtime, cấu hình và điều kiện platform. Nếu các điều kiện thay đổi, một chênh lệch latency hoặc cost có thể đến từ nhiều nguyên nhân khác nhau. Vì vậy, những hướng nghiên cứu này liên hệ với nhau: muốn tối ưu resource management, ta phải đo và quan sát hành vi ứng dụng trong một bối cảnh có thể giải thích được.

### Điều khiển diagram và figure

Khi vào slide — Đặt bài toán quản lý và quan sát cùng một application. Đọc đoạn 1.

Bấm 1 — Đi sâu vào cost, latency và utilization. Đọc đoạn 2.

Bấm 2 — Theo nhánh tracing và debugging. Đọc đoạn 3.

Bấm 3 — Nêu điều kiện để benchmarking có ý nghĩa. Đọc đoạn 4.

### Chuyển động khi giữ slide

Khi giữ nhịp, viền của nhóm hoặc nhánh đang giải thích tiếp tục được nhấn nhẹ. Các vị trí và quan hệ trong sơ đồ giữ cố định; việc nhấn không biểu diễn một thay đổi định lượng.

### Nguồn và phạm vi

[B] §9.1, PDF tr. 16; §9.5, PDF tr. 18; Figure 9, PDF tr. 16.

§9 trình bày research opportunities. Không diễn đạt thành mọi platform đều chưa có tracing, monitoring hoặc benchmark.
