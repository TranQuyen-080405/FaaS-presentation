# User-side Optimization

**Mục nội dung:** 22. **Phần:** 3.

### Ý nghĩa và mạch lập luận

Slide chuyển từ nguyên nhân hệ thống sang các quyết định user có thể đánh giá bằng trace. Thí nghiệm video-processing buộc phải đọc đồng thời resource-time và actual bill, để tránh tối ưu một đại lượng rồi kết luận nhầm về tổng chi phí.

### Nội dung trên slide

- Select and tune configurations using workload traces
- Video case: GB-seconds fell 66.7%; total bill rose 76.7%

### Speaker Script

Từ phía user, tác giả đề xuất bắt đầu bằng execution trace của workload thực tế. Trace giúp xem thời gian chạy, nhu cầu tài nguyên, pattern invocation và những thành phần chi phí liên quan. Trên cơ sở đó, user mới chọn platform và cấu hình phù hợp với billing model, concurrency, keep-alive và serving architecture.

Những lựa chọn có thể đi theo các hướng khác nhau. Merging có thể giảm số invocation; decomposition có thể giúp dùng tài nguyên phù hợp hơn; always-ready instances có thể giảm cold start nhưng làm thay đổi phần tài nguyên được giữ sẵn. Concurrency và CPU/RAM cũng cần được tune theo yêu cầu hiệu năng.

Trong thí nghiệm video-processing của paper, tác giả chia công việc thành nhiều execution ngắn để tận dụng hành vi CPU allocation. Kết quả billable memory GB-seconds trung bình giảm 66,7%. Nếu dừng ở metric này, ta có thể cho rằng phương án mới đã tiết kiệm đáng kể tài nguyên tính phí.

Tuy nhiên, actual bill lại tăng 76,7% vì số invocation và khoản fee cố định. Hai kết quả cùng thuộc thí nghiệm đó. Bài học là đánh giá thay đổi bằng toàn bộ mục tiêu của application: tổng cost, latency và hành vi tài nguyên; một metric riêng lẻ không đủ để kết luận phương án nào tốt hơn.

### Điều khiển diagram và figure

Khi vào slide — Bắt đầu từ execution trace và yêu cầu workload. Đọc đoạn 1.

Bấm 1 — Đặt các lựa chọn platform, concurrency và rightsizing. Đọc đoạn 2.

Bấm 2 — Đọc riêng kết quả giảm GB-seconds của video case. Đọc đoạn 3.

Bấm 3 — Đọc actual bill rồi đánh giá tổng mục tiêu ứng dụng. Đọc đoạn 4.

### Chuyển động khi giữ slide

Khi giữ nhịp, viền của nhóm hoặc nhánh đang giải thích tiếp tục được nhấn nhẹ. Các vị trí và quan hệ trong sơ đồ giữ cố định; việc nhấn không biểu diễn một thay đổi định lượng.

### Nguồn và phạm vi

[Demystifying Serverless Costs on Public Platforms: Bridging Billing, Architecture, and OS Scheduling](https://dl.acm.org/doi/10.1145/3767295.3769374) §4.3, PDF tr. 13; §5, PDF tr. 14.

Đây là kết quả một thực nghiệm của tác giả, không phải mức tác động mặc định của function decomposition. Always-ready instances có chi phí giữ tài nguyên.
