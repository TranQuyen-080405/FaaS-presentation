# Fallacies and Pitfalls

**Mục nội dung:** 18b. **Phần:** 2.

### Ý nghĩa và mạch lập luận

Slide cân bằng phần phân tích nhược điểm bằng yêu cầu so sánh ở cấp application. Nó giữ được lập luận của Berkeley về operational work, đồng thời nêu các pitfall về predictability, portability và elasticity. Kết luận hướng người nghe đến tiêu chí đánh giá, thay vì một xếp hạng tuyệt đối giữa serverless và serverful.

### Nội dung trên slide

- So sánh cùng yêu cầu phục vụ của application
- Tính cả operational work, portability và backend elasticity

### Speaker Script

Đến đây, các benchmark có thể tạo cảm giác serverless luôn tốn kém hơn. Bài Berkeley nhắc rằng phải so toàn bộ khả năng phục vụ mà ứng dụng cần. Giá của một function và giá của một VM cùng memory chưa phản ánh đầy đủ availability, monitoring, scaling và công việc vận hành.

Với workload không liên tục, lượng idle resource được giữ sẵn cũng ảnh hưởng đến chi phí. Khi yêu cầu latency thấp, tác giả nêu pre-warming như một cách tiếp cận, nhưng cách đó có đánh đổi tài nguyên. Vì vậy, phải xem cùng điều kiện phục vụ rồi mới đánh giá số tiền và hiệu năng của từng phương án.

Portability là một điểm khác. Dù cùng viết bằng Python hoặc JavaScript, invocation semantics và packaging có thể khác giữa provider. Application còn phụ thuộc vào các dịch vụ BaaS. Những khác biệt này giải thích vì sao cùng ngôn ngữ chưa đủ để việc chuyển nền tảng trở nên đơn giản.

Các pitfall còn gồm cost unpredictability và backend service có elasticity hạn chế. Một function scale tốt vẫn có thể phụ thuộc vào một thành phần khác phản ứng chậm hơn với tải. Bởi vậy, đơn vị đánh giá cuối cùng nên là application cùng các yêu cầu của nó, bao gồm cả computation, backend services và phần công việc vận hành.

### Điều khiển diagram và figure

Khi vào slide — Bắt đầu từ yêu cầu phục vụ của application. Đọc đoạn 1.

Bấm 1 — Đặt resource pricing cạnh idle capacity. Đọc đoạn 2.

Bấm 2 — Bổ sung availability, scaling và operational work. Đọc đoạn 3.

Bấm 3 — Đánh giá portability, BaaS và backend elasticity. Đọc đoạn 4.

### Chuyển động khi giữ slide

Khi giữ nhịp, viền của nhóm hoặc nhánh đang giải thích tiếp tục được nhấn nhẹ. Các vị trí và quan hệ trong sơ đồ giữ cố định; việc nhấn không biểu diễn một thay đổi định lượng.

### Nguồn và phạm vi

[D] §5, PDF tr. 22–23.

Pre-warming là cách tác giả năm 2019 thảo luận, có đánh đổi tài nguyên. Không chuyển thành bảo đảm latency hoặc gợi ý đây luôn là phương án rẻ nhất.
