# Towards General-Purpose Serverless

**Thời lượng:** 2:00 · 13:00–15:00.

**Thông điệp:** Serverless đa dụng cần giữ sự đơn giản và làm rõ quan hệ giữa dữ liệu, tài nguyên, hiệu năng và chi phí.

### Speaker Script

Để hỗ trợ nhiều loại ứng dụng hơn, serverless cần cho phép hệ thống quản lý cả tính toán, dữ liệu và yêu cầu hiệu năng của chương trình.

Trong kiến trúc được đề xuất, ứng dụng cung cấp quan hệ phụ thuộc giữa các tác vụ và những yêu cầu về độ trễ hoặc chi phí. Hệ thống sử dụng thông tin này để lựa chọn tài nguyên, bố trí thực thi và điều phối trao đổi dữ liệu.

Tài nguyên có thể gồm CPU, GPU và các bộ tăng tốc chuyên dụng. Khả năng sử dụng phần cứng phù hợp cho từng loại tính toán là một hướng được các paper đặt ra. Việc lựa chọn cần xét cả thời gian thực thi lẫn chi phí, thay vì chỉ tăng lượng tài nguyên được cấp.

Hiệu năng cũng cần được xem cùng sự cô lập và bảo mật. Đặt chương trình gần dữ liệu có thể giảm truyền qua mạng, nhưng hệ thống vẫn phải kiểm soát quyền truy cập và việc chia sẻ tài nguyên giữa các ứng dụng.

Review 2026 nhấn mạnh nhu cầu đánh giá có thể tái lập. Kết quả đo cần đi kèm chương trình thử nghiệm, cấu hình, cách tính phí và thời điểm khảo sát. Với các dịch vụ thay đổi thường xuyên, những điều kiện này quyết định kết quả có thể áp dụng và so sánh đến đâu.

Serverless đã giảm đáng kể công việc quản lý hạ tầng nhờ tự động cấp phát và co giãn. Các nghiên cứu cho thấy việc mở rộng mô hình này sang những ứng dụng nhiều dữ liệu và cần phối hợp chặt chẽ đòi hỏi cải thiện lưu trữ, giao tiếp và quản lý tài nguyên. Những cải thiện đó cần giữ được sự đơn giản cho lập trình viên, đồng thời đáp ứng yêu cầu về hiệu năng và chi phí của ứng dụng.

### Điều khiển hình


Khi vào slide — Giới thiệu mô hình lập trình cho compute, data và mục tiêu ứng dụng; giải thích hai tầng trên. (đoạn 1, 2).

Bấm 1 — Đến “Tài nguyên có thể gồm”: hiện base cloud và hardware; CPU/GPU/TPU là ví dụ phần cứng. (đoạn 3).

Bấm 2 — Đến “Hiệu năng cũng cần”: hiện dòng điều phối / isolation; chỉ IAM và ranh giới dịch vụ. (đoạn 4).

Bấm 3 — Đến “Review 2026 nhấn mạnh”: hiện feedback; gắn đo lường với cấu hình, billing và thời điểm khảo sát. (đoạn 5).

Bấm 4 — Đến “Serverless đã giảm”: hiện ba điểm kết luận; giữ hình đầy đủ đến hết bài. (đoạn 6).

**Nguồn:** [R26], §7, §9, §11.1; [C26], §5, §7; [B19]/[S19], §4 cho tầm nhìn nền tảng.
